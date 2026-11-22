"""`mh`: the command line of mathharness."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

from . import __version__, evidence, journal, review
from .blueprint import KINDS, Blueprint
from .check import check as run_check
from .project import NotAProject, Project, load
from .status import Ledger
from .text import clip as text_clip
from .text import paint, render_banner, render_brief, render_show, render_status

HUMAN_ONLY = "This is the mathematician's to do, not an agent's."
FROZEN = ("PROBLEM.md is the mathematician's question and is frozen. If it should change, tell them what and why; "
          "they change it and run `mh problem accept`.")
CHECKS_ONLY = "Records under checks/ are written only by `mh review`, `mh verify` and `mh sign`."


class Fail(Exception):
    """An error the user can act on; printed without a traceback."""


def _project(args: argparse.Namespace) -> Project:
    return load(Path(args.dir) if getattr(args, "dir", None) else None)


def _node(ledger: Ledger, node_id: str):
    if node_id in ledger.bp:
        return ledger.bp[node_id]
    close = [n for n in ledger.bp.nodes if node_id in n]
    hint = f" Did you mean: {', '.join(close[:5])}?" if close else " `mh status --all` lists them."
    raise Fail(f"There is no statement `{node_id}` in the blueprint.{hint}")


def _read_text(source: str) -> str:
    if source == "-":
        return sys.stdin.read()
    p = Path(source)
    if not p.is_file():
        raise Fail(f"{source}: no such file")
    return p.read_text(encoding="utf-8")


def _headless_agent() -> bool:
    return bool(os.environ.get("MH_HEADLESS"))


# --- commands ----------------------------------------------------------------------------------------------
def cmd_init(args: argparse.Namespace) -> int:
    from .scaffold import init

    root = Path(args.folder).resolve()
    title = args.title
    if not title and sys.stdin.isatty():
        title = input("The problem, as a title (one line; you write the details next): ").strip()
    try:
        made = init(root, title=title or "", git=not args.no_git)
    except ValueError as e:
        raise Fail(str(e)) from e
    print(render_banner() + "\n")
    print(f"A new project in {root}")
    for line in made:
        print(f"  {line}")
    print(
        "\nNext:\n"
        f"  cd {root}\n"
        "  claude          (or codex, or any agent program) and say:  set up the problem with me\n"
        "\nThe agent interviews you, writes PROBLEM.md in your words and sketches a first route to the goal.\n"
        "Or write PROBLEM.md yourself and run `mh problem accept`."
    )
    return 0


def cmd_upgrade(args: argparse.Namespace) -> int:
    from .scaffold import write_agent_files

    project = _project(args)
    for line in write_agent_files(project.root, project.name, project.problem_title()):
        print(f"  {line}")
    if args.lean_tools:
        from .scaffold import lean_tools

        print(f"  {lean_tools(project.root)}")
    print("The agents' instructions in this project now match mathharness " + __version__ + ".")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    project = _project(args)
    ledger = Ledger(project)
    if args.json:
        from .model import snapshot

        print(json.dumps(snapshot(project, ledger), ensure_ascii=False, indent=1))
        return 0
    print(render_status(project, ledger, show_all=args.all))
    return 0


def cmd_brief(args: argparse.Namespace) -> int:
    project = _project(args)
    print(render_brief(project, Ledger(project)))
    return 0


def cmd_next(args: argparse.Namespace) -> int:
    project = _project(args)
    ledger = Ledger(project)
    steps = ledger.next_steps()
    if args.json:
        print(json.dumps([{"action": a, "node": n, "why": w} for a, n, w in steps], ensure_ascii=False, indent=1))
        return 0
    try:        # in a cycle of `mh run`: the agent sees how long it still has before it is cut off
        ends = float(os.environ.get("MH_CYCLE_ENDS") or 0)
    except ValueError:
        ends = 0.0
    if ends:
        print(f"This cycle is stopped at {time.strftime('%H:%M', time.localtime(ends))}, in {max(0, int(ends - time.time())) // 60} "
              "minutes. What is not in the files and committed by then is lost.\n")
    if ledger.goal_reached():
        print("The goal is solid. What is left is the write-up: `mh paper`.")
    if not steps and not ledger.goal_reached():
        print("Nothing on the route to the goal is waiting. Either the route is complete up to open conjectures, "
              "or the goal needs a new route.")
    for action, node_id, why in steps:
        title = f"{ledger.bp[node_id].title}  [{node_id}]" if node_id else ""
        print(f"{action:<8}{title}\n        {why}")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    project = _project(args)
    ledger = Ledger(project)
    print(render_show(project, ledger, _node(ledger, args.id).id))
    return 0


def cmd_new(args: argparse.Namespace) -> int:
    from . import frontmatter
    from .blueprint import ID

    project = _project(args)
    if not ID.match(args.id):
        raise Fail("An id is lower-case letters, digits and hyphens, for example `path-eigenvalues`.")
    path = project.blueprint_dir / f"{args.id}.md"
    if path.exists():
        raise Fail(f"{project.rel(path)} exists already.")
    meta: dict[str, object] = {"kind": args.kind, "title": args.title or args.id.replace("-", " ").capitalize()}
    if args.uses:
        meta["uses"] = [u.strip() for u in args.uses.split(",") if u.strip()]
    if args.kind == "cited":
        meta["source"] = args.source or "TODO: author, title, journal or publisher (year), theorem or page"
    if args.kind == "computation":
        meta["check"] = "TODO: the command that re-runs it, e.g. python3 code/script.py"
        meta["bounds"] = "TODO: exactly what is enumerated or searched"
    body = "TODO: the statement, complete and precise; every symbol defined, other statements linked as `[[their-id]]`.\n"
    if args.kind in ("lemma", "proposition", "theorem", "corollary"):
        body += "\n## Plan\nHow this could be proved. Rename this section to `## Proof` once it is a proof.\n"
    project.blueprint_dir.mkdir(exist_ok=True)
    path.write_text(frontmatter.dump(meta) + "\n" + body, encoding="utf-8")
    print(project.rel(path))
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    project = _project(args)
    findings = run_check(project)
    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]
    for f in errors:
        print(f"{paint('error', '31')}    {f.where}: {f.text}")
    if not args.quiet:
        for f in warnings:
            print(f"{paint('warning', '33')}  {f.where}: {f.text}")
    n = len(Blueprint(project))
    if errors:
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s) in {n} statement(s). Fix the errors; the record is not consistent.")
        return 1
    if args.strict and warnings:
        print(f"\n{len(warnings)} warning(s) in {n} statement(s) (--strict).")
        return 1
    if not args.quiet:
        print(f"OK: {n} statement(s)" + (f", {len(warnings)} warning(s)" if warnings else "") + ".")
    return 0


def cmd_packet(args: argparse.Namespace) -> int:
    project = _project(args)
    ledger = Ledger(project)
    print(review.packet(project, ledger, _node(ledger, args.id)))
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    project = _project(args)
    ledger = Ledger(project)
    node = _node(ledger, args.id)
    if node.kind in ("definition", "conjecture"):
        raise Fail(f"A {node.kind} has nothing to review. (A conjecture with a proof becomes a lemma or a theorem.)")
    if node.kind != "cited" and not node.has_proof:
        raise Fail(f"`{node.id}` has no proof yet (no `## Proof` section, Lean declaration or computation).")
    if args.via:
        print(f"Asking {args.via} for a blind review of: {node.title} …", flush=True)
        try:
            verdict, report, model = review.external(project, ledger, node, args.via, model=args.model or "")
        except RuntimeError as e:
            raise Fail(str(e)) from e
        by = args.by or f"{args.via} (headless, blind)"
    else:
        if not args.verdict or not args.report:
            raise Fail("Give the verdict and the report:  mh review <id> --verdict pass|gap|false --by <who> --report <file>\n"
                       "or let another program review it:  mh review <id> --via claude|codex")
        verdict, report, model = args.verdict, _read_text(args.report), args.model or ""
        by = args.by or "reviewer"
        if args.read and args.read != ledger.bp.seal(node.id):
            raise Fail(f"`{node.id}`, its proof or what it uses has changed since the packet you read. A review is of "
                       f"the present text: take the packet again (`mh packet {node.id}`), read it, and record that.")
        earlier = review.on_record(project, node.id, report)
        if earlier is not None:
            raise Fail(f"This report is on record already ({project.rel(earlier)}). A review is a new reading of the "
                       "present text: write your own report to a new file and record that.")
    if by.startswith("human:") and _headless_agent():
        raise Fail(HUMAN_ONLY)
    problems = review.lint_report(project, verdict, report)
    looked_up, not_found = review.quotes(project, node, verdict, report)
    if not by.startswith("human:"):
        refused = [p for p in ([] if args.via else problems) + [not_found] if p]
        if refused:
            if args.via:  # what the other program wrote is not lost with the refusal
                print(report + "\n")
            raise Fail("The report is not taken:\n" + "\n".join(f"  - {p}" for p in refused) +
                       "\nA review shows its work. `mh packet " + node.id + "` says what is asked.")
        if problems:
            report += "\n\n> mathharness: this report was taken although " + "; ".join(problems) + "."
        if not args.via and not args.read:
            report += ("\n\n> mathharness: this report does not say which packet was read (no `--read`); it is recorded "
                       "for the text as it was when the report was filed.")
    if looked_up:
        report = report.rstrip() + "\n\n> mathharness: " + looked_up
    path = review.record(project, ledger, node, verdict, by, report, model=model)
    after = Ledger(project).states[node.id]
    print(f"Recorded: {verdict} by {by}  ({project.rel(path)})")
    if looked_up:
        print(looked_up[0].upper() + looked_up[1:])
    print(f"{node.title} [{node.id}] is now: {after.status}" + (f" ({after.how})" if after.how else ""))
    for note in after.notes:
        print(f"  - {note}")
    return 0


def cmd_sign(args: argparse.Namespace) -> int:
    project = _project(args)
    if _headless_agent():
        raise Fail(HUMAN_ONLY)
    ledger = Ledger(project)
    node = _node(ledger, args.id)
    if args.false is not None and args.gap is not None:
        raise Fail("Either --gap or --false, not both.")
    verdict = "false" if args.false is not None else ("gap" if args.gap is not None else "pass")
    if verdict != "pass" and not (args.false or args.gap or "").strip():
        raise Fail(f'Say why:  mh sign {args.id} --{verdict} "what is wrong"')
    note = args.false or args.gap or args.note or ""
    who = f"human:{project.git_user()}"
    if sys.stdin.isatty() and not args.yes:
        print(render_show(project, ledger, node.id))
        word = {"pass": "correct as written", "gap": "not proved as written", "false": "false"}[verdict]
        if input(f"\nSign as {who} that this is {word}? [y/N] ").strip().lower() not in ("y", "yes"):
            print("Nothing recorded.")
            return 1
    body = f"Signed by {who}: " + {"pass": "read and found correct as written.", "gap": "the proof does not hold as written.",
                                    "false": "the statement is false."}[verdict]
    if note:
        body += f"\n\n{note}"
    path = evidence.write(project, node.id, "sign", verdict, ledger.bp.seal(node.id), who, body,
                          statement=node.statement_hash)
    after = Ledger(project).states[node.id]
    print(f"Signed ({verdict}) as {who}: {project.rel(path)}\n{node.title} [{node.id}] is now: {after.status}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    from .verify import verify

    project = _project(args)
    ledger = Ledger(project)
    elsewhere = 0
    if args.ids:
        nodes = [_node(ledger, i) for i in args.ids]
        for n in nodes:
            if not (n.lean or n.check):
                raise Fail(f"`{n.id}` names no Lean declaration (`lean:`) and no computation (`check:`) to run.")
    else:
        nodes = [n for n in ledger.bp if (n.lean or n.check)]
        if not args.all:  # only what has no passing machine check of the present text
            nodes = [n for n in nodes if (machine := ledger.states[n.id].machine) is None or machine.verdict != "pass"]
        if not (args.all or args.everything):  # and only what the goal rests on
            route = set(ledger.route())
            elsewhere = sum(1 for n in nodes if n.id not in route)
            nodes = [n for n in nodes if n.id in route]
    more = (f" {elsewhere} statement(s) off the route to the goal have a Lean proof or a computation that is not "
            "checked here: `mh verify --everything`.") if elsewhere else ""
    if not nodes:
        print(("Nothing to verify on the route to the goal." if not args.ids else "Nothing to verify.") + more)
        return 0
    if any(n.lean for n in nodes) and project.has_lean and not (project.lean_dir / ".lake").exists():
        print(f"The Lean project in {project.rel(project.lean_dir)}/ has not been built here: the first build can take long.\n"
              f"If it uses Mathlib, stop now (Ctrl-C) and fetch the prebuilt files first:  cd {project.rel(project.lean_dir)} && lake exe cache get\n")
    passed = failed = skipped = 0
    stopped = False
    try:
        for i, n in enumerate(nodes, start=1):
            what = " and ".join(w for w, on in (("Lean", n.lean), (f"`{text_clip(n.check, 70)}` (at most {n.meta.get('timeout') or 600} s)", n.check)) if on)
            print(f"[{i}/{len(nodes)}] {n.title} [{n.id}]: {what} …", flush=True)
            for kind, path, message in verify(project, ledger.bp, n):
                if path is None:
                    skipped += 1
                    print(f"  {kind:<5}{paint('not run', '33')}  {message}")
                    continue
                rec = next(r for r in evidence.load(project).get(n.id, []) if r.path == path)
                line = next((ln for ln in rec.body.split("\n") if ln.startswith("**")), "").replace("**", "")
                print(f"  {kind:<5}{paint(rec.verdict, '32' if rec.verdict == 'pass' else '31')}  {line}  ({project.rel(path)})")
                passed += rec.verdict == "pass"
                failed += rec.verdict != "pass"
    except KeyboardInterrupt:
        stopped = True
        print("\nStopped. What was checked so far is recorded.")
    print(f"\n{passed} passed, {failed} failed" + (f", {skipped} could not be run here (nothing recorded for those)" if skipped else "") + "." + more)
    if skipped or stopped:
        why = [f"{skipped} check(s) could not be run"] if skipped else []
        why += [f"{len(nodes) - i + 1} statement(s) were not finished"] if stopped else []
        print("Not complete: " + " and ".join(why) + ". This is not a pass.")
    return 1 if failed or skipped or stopped else 0


def cmd_problem(args: argparse.Namespace) -> int:
    project = _project(args)
    if args.action == "show":
        print(project.problem_text())
        frozen = project.problem_frozen()
        state = "not accepted yet" if not frozen else ("as accepted" if frozen == project.problem_hash() else "CHANGED since it was accepted")
        print(f"\n({state})")
        return 0
    if _headless_agent():
        raise Fail(HUMAN_ONLY)
    if not project.problem_text().strip():
        raise Fail("PROBLEM.md is empty. Write the question first, in your own words.")
    first = not project.problem_frozen()
    if not first and project.problem_frozen() == project.problem_hash():
        print("PROBLEM.md is as you accepted it. Nothing to do.")
        return 0
    if not first and not args.reason:
        raise Fail('The question changed. Say why, for the record:  mh problem accept --reason "..."')
    project.freeze_problem()
    if not first:
        journal.add(project, "decision", "The question was changed by " + project.git_user(), args.reason or "")
        print("The changed question is accepted and the change is in the journal. Every statement keeps its checks;\n"
              "look at the goal statement again: does it still answer the question?")
    else:
        print("The question is accepted. From now on only you change PROBLEM.md (`mh problem accept --reason ...`).")
    return 0


def cmd_log(args: argparse.Namespace) -> int:
    project = _project(args)
    if not args.title:
        entries = journal.load(project)
        if args.dead_end:
            entries = [e for e in entries if e.kind == "dead-end"]
        if not entries:
            print("The journal is empty.")
        for e in entries[-(args.last or 30):]:
            mark = {"dead-end": "✗", "question": "?" if e.open else "!", "decision": "!", "note": "·"}.get(e.kind, "·")
            why = f" — {e.meta.get('why')}" if e.meta.get("why") else ""
            print(f"{e.at[:10]} {mark} {e.title}{why}   [{e.id}]")
        return 0
    kind = "dead-end" if args.dead_end else ("decision" if args.decision else "note")
    if kind == "dead-end" and not args.why:
        raise Fail('A dead end says what killed it:  mh log --dead-end "what was tried" --why "why it cannot work"')
    nodes = [n.strip() for n in (args.node or "").split(",") if n.strip()]
    body = _read_text(args.body) if args.body else ""
    e = journal.add(project, kind, args.title, body, why=args.why, reopen_if=args.reopen_if, nodes=nodes)
    print(project.rel(e.path))
    return 0


def cmd_ask(args: argparse.Namespace) -> int:
    project = _project(args)
    nodes = [n.strip() for n in (args.node or "").split(",") if n.strip()]
    e = journal.add(project, "question", args.question, args.context or "", nodes=nodes, blocking=bool(args.blocking))
    print(f"Asked. It shows under 'needs you' in `mh status`.  [{e.id}]")
    return 0


def cmd_answer(args: argparse.Namespace) -> int:
    project = _project(args)
    if _headless_agent():
        raise Fail(HUMAN_ONLY)
    open_now = [q for q in journal.load(project) if q.open]
    if args.id.isdigit():  # the n-th open question, as `mh status` numbers them
        e = open_now[int(args.id) - 1] if 0 < int(args.id) <= len(open_now) else None
    else:
        e = journal.find(project, args.id)
    if e is None or e.kind != "question":
        open_q = [q for q in journal.load(project) if q.open]
        raise Fail(f"No question `{args.id}`." + (" Open: " + ", ".join(q.id for q in open_q) if open_q else " None is open."))
    if not e.open:
        raise Fail(f"That question is answered already: {e.title}\nA new decision goes into the journal: mh log --decision \"...\"")
    journal.answer(project, e, args.text, f"human:{project.git_user()}")
    print(f"Answered: {e.title}")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    project = _project(args)
    words = [w.lower() for w in args.words]
    hits: list[tuple[int, str, str]] = []
    for sub in ("blueprint", "journal", "refs", "notes"):
        d = project.root / sub
        if not d.is_dir():
            continue
        for path in sorted(d.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in (".md", ".txt", ".tex", ".lean", ".py"):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            low = text.lower()
            score = sum(low.count(w) for w in words)
            if not all(w in low for w in words):
                continue
            line = next((ln.strip() for ln in text.split("\n") if any(w in ln.lower() for w in words)), "")
            hits.append((score, project.rel(path), line[:150]))
    hits.sort(key=lambda h: -h[0])
    if not hits:
        print("Nothing in the blueprint, the journal, refs/ or notes/ contains all of: " + " ".join(args.words))
        return 1
    for _, where, line in hits[:25]:
        print(f"{where}\n    {line}")
    return 0


def cmd_view(args: argparse.Namespace) -> int:
    from . import view

    project = _project(args)
    if args.serve:
        return view.serve(project, port=args.port)
    out = view.build(project, Path(args.out) if args.out else None, single=args.single_file)
    print(f"The page: {out}" + ("  (one file: it can be mailed or attached as it is)" if args.single_file else ""))
    if args.open:
        import webbrowser

        webbrowser.open(out.as_uri())
    return 0


def cmd_paper(args: argparse.Namespace) -> int:
    from . import paper

    project = _project(args)
    if args.leanblueprint:
        from . import leanblueprint

        out, summary = leanblueprint.export(project, Path(args.out) if args.out else None, solid_only=args.solid_only)
        print(f"The blueprint as the content file of a Lean blueprint: {project.rel(out)}\n{summary}\n"
              "In a leanblueprint project it takes the place of blueprint/src/content.tex.")
        return 0
    out = paper.build(project, Path(args.out) if args.out else None, solid_only=args.solid_only)
    print(f"LaTeX written: {project.rel(out)}\nCompile with:  latexmk -pdf {project.rel(out)}   (or tectonic)")
    return 0


def cmd_import_blueprint(args: argparse.Namespace) -> int:
    from . import leanblueprint

    project = _project(args)
    try:
        print(leanblueprint.import_tex(project, Path(args.file), dry_run=args.dry_run))
    except ValueError as e:
        raise Fail(str(e)) from e
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    from .run import run

    project = _project(args)
    if args.stop:
        (project.state_dir / "STOP").write_text("stop\n", encoding="utf-8")
        print("The run stops after its current cycle.")
        return 0
    cfg = project.config["run"]
    findings = [f for f in run_check(project) if f.level == "error" and f.where == "PROBLEM.md"]
    if findings or not project.problem_frozen():
        raise Fail("The question is not settled: " + (findings[0].text if findings else "accept it first with `mh problem accept`."))
    return run(
        project,
        hours=args.hours if args.hours is not None else float(cfg["hours"]),
        usd=args.usd if args.usd is not None else float(cfg["usd"]),
        cycles=args.cycles or 0,
        host=args.host or str(cfg["host"]),
        model=args.model or str(cfg.get("model") or ""),
        unattended=args.unattended,
    )


def cmd_doctor(args: argparse.Namespace) -> int:
    import shutil
    import subprocess

    def have(cmd: str, flag: str = "--version") -> str:
        path = shutil.which(cmd) or (str(Path.home() / ".elan/bin" / cmd) if (Path.home() / ".elan/bin" / cmd).exists() else None)
        if not path:
            return ""
        try:
            out = subprocess.run([path, flag], capture_output=True, text=True, timeout=20)
            return (out.stdout or out.stderr).strip().split("\n")[0][:60] or "installed"
        except (OSError, subprocess.TimeoutExpired):
            return "installed"

    rows = [
        ("python", f"{sys.version.split()[0]}", True, ""),
        ("git", have("git"), True, "needed: the record lives in git"),
        ("claude", have("claude"), False, "Claude Code: an agent program (one is enough)"),
        ("codex", have("codex"), False, "Codex: an agent program; also a reviewer of another model family"),
        ("openmath", "key set" if os.environ.get("OPENMATHMODEL_PLATFORM_TOKEN") else "", False,
         "Open Math OS: a reviewer of a third model family; needs your platform key in OPENMATHMODEL_PLATFORM_TOKEN"),
        ("lake", have("lake"), False, "Lean: only for machine-checked proofs (https://lean-lang.org/install/)"),
        ("latexmk", have("latexmk") or have("tectonic"), False, "TeX: only to compile `mh paper`"),
    ]
    ok = True
    for name, found, needed, what in rows:
        mark = paint("✔", "32") if found else (paint("✗", "31") if needed else "–")
        print(f"  {mark} {name:<8} {found or 'not found':<40} {'' if found else what}")
        ok = ok and (bool(found) or not needed)
    if not any(r[1] for r in rows[2:4]):
        print("\n  No agent program found. Install Claude Code or Codex; `mh` itself never talks to a model.")
    try:
        project = _project(args)
    except NotAProject:
        print("\n  (not inside a project: `mh init <folder>` starts one)")
        return 0 if ok else 1
    findings = run_check(project)
    errors = [f for f in findings if f.level == "error"]
    print(f"\n  project {project.name}: {len(Blueprint(project))} statement(s), "
          + (f"{len(errors)} error(s) - see `mh check`" if errors else "record consistent"))
    if project.has_lean:
        mcp = project.root / ".mcp.json"
        if not (mcp.is_file() and "lean-lsp" in mcp.read_text(encoding="utf-8", errors="replace")):
            print("  – Lean: the agents prove much faster with the Lean language-server tools (the lean-lsp-mcp server);"
                  " optional, see docs/concepts.md")
    hook = project.root / ".git/hooks/pre-commit"
    if project.is_git() and not hook.exists():
        print("  – no pre-commit hook: `mh upgrade` installs it (git never copies hooks into a clone)")
    return 0 if ok and not errors else 1


def cmd_hook(args: argparse.Namespace) -> int:
    """Called by the agent program's hooks. Never fails loudly: outside a project it does nothing."""
    try:
        project = load()
    except NotAProject:
        return 0
    if args.event == "session-start":
        source = "startup"
        if not sys.stdin.isatty():
            try:
                data = json.loads(sys.stdin.read() or "{}")
                source = str(data.get("source") or "startup") if isinstance(data, dict) else "startup"
            except (json.JSONDecodeError, OSError, ValueError):
                pass
        out: dict[str, object] = {}
        try:
            ledger = Ledger(project)
            context = "mathharness project. This is `mh brief`:\n\n" + render_brief(project, ledger)
            if not project.problem_frozen():
                if "<!--" in project.problem_text() or len(project.problem_text()) < 200:
                    context += "\n\nThe problem is not written yet. Offer to set it up with the mathematician (the mh-new skill)."
                else:
                    context += ("\n\nPROBLEM.md is written but not accepted yet. Ask the mathematician to read it; when they "
                                "agree, run `mh problem accept` for them.")
            if source in ("startup", "resume"):  # the person sees the mark once, when the session opens
                out["systemMessage"] = "\n" + render_banner(project, ledger)
        except Exception as e:  # a broken record must not break the session
            context = f"mathharness: `mh brief` failed ({e}); run `mh check`."
        out["hookSpecificOutput"] = {"hookEventName": "SessionStart", "additionalContext": context}
        print(json.dumps(out, ensure_ascii=False))
        return 0
    if args.event == "pre-tool":
        try:
            data = json.loads(sys.stdin.read() or "{}")
        except json.JSONDecodeError:
            return 0
        if not isinstance(data, dict):
            return 0
        tool = str(data.get("tool_name") or "")
        given = data.get("tool_input")
        tin: dict = given if isinstance(given, dict) else {}

        def decide(decision: str, reason: str) -> int:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                                     "permissionDecisionReason": reason}}))
            return 0

        if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
            raw = str(tin.get("file_path") or tin.get("notebook_path") or "")
            if raw:
                p = Path(raw) if Path(raw).is_absolute() else Path(str(data.get("cwd") or ".")) / raw
                try:
                    rel = p.resolve().relative_to(project.root).as_posix()
                except ValueError:
                    return 0
                if rel == "PROBLEM.md" and project.problem_frozen():
                    return decide("deny", FROZEN)
                if rel.startswith("checks/"):
                    return decide("deny", CHECKS_ONLY)
                if rel == "mh.toml" and project.problem_frozen():
                    text = " ".join(str(tin.get(k) or "") for k in ("old_string", "new_string", "content"))
                    hashes = set(re.findall(r'sha256\s*=\s*"([0-9a-f]*)"', text))
                    if (hashes or "sha256" in text) and hashes != {project.problem_frozen()}:
                        return decide("deny", "The fingerprint of the question in mh.toml is written by `mh problem accept` "
                                              "only, and that is the mathematician's to run.")
        if tool == "Bash":
            cmd = str(tin.get("command") or "")
            mh = r"\b(?:mh|mathharness)\b(?:\s+-C\s+\S+)?\s+"
            if re.search(mh + r"(?:sign\b|answer\b|problem\s+accept\b)", cmd) or \
                    (re.search(mh + r"review\b", cmd) and re.search(r"--by[\s=]+[\"']?human:", cmd)):
                return decide("ask", "This records the mathematician's own word (a signature, an answer, or the question). "
                                     "Allow it only if you said so.")
            writes = r"(?:>|\btee\b|\bsed\s+(?:-\w+\s+)*-i|\bmv\b|\bcp\b|\brm\b|\btruncate\b|\bdd\b)"
            if project.problem_frozen() and re.search(r"\bPROBLEM\.md\b", cmd) and re.search(writes, cmd):
                return decide("deny", FROZEN)
            if re.search(r"(?:^|[\s\"'=/])checks/", cmd) and re.search(writes, cmd):
                return decide("deny", CHECKS_ONLY)
        return 0
    return 0


# --- the parser ----------------------------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mh",
        description="mathharness: a research blueprint that AI agents and a mathematician work on together.",
        epilog="Start: `mh init <folder>`, then open your agent program there. Where things stand: `mh status`.",
    )
    p.add_argument("--version", action="version", version=f"mathharness {__version__}")
    p.add_argument("-C", dest="dir", metavar="DIR", help="work in this project instead of the current folder")
    sub = p.add_subparsers(dest="command", metavar="<command>")

    def add(name: str, func, help: str, **kw) -> argparse.ArgumentParser:
        if help is argparse.SUPPRESS:  # internal: not listed
            sp = sub.add_parser(name, **kw)
        else:
            sp = sub.add_parser(name, help=help, description=help, **kw)
        sp.set_defaults(func=func)
        return sp

    s = add("init", cmd_init, "start a project in a folder")
    s.add_argument("folder", nargs="?", default=".")
    s.add_argument("--title", help="the problem as a one-line title")
    s.add_argument("--no-git", action="store_true", help="do not create a git repository")

    s = add("status", cmd_status, "where the research stands")
    s.add_argument("--all", action="store_true", help="every statement, also those off the route to the goal")
    s.add_argument("--json", action="store_true", help="the whole state as JSON")

    add("brief", cmd_brief, "what an agent reads before it starts: status, dead ends, the rules")

    s = add("next", cmd_next, "what is worth doing now, in order")
    s.add_argument("--json", action="store_true")

    s = add("show", cmd_show, "one statement: its text, how far it is checked and why, its checks")
    s.add_argument("id")

    s = add("new", cmd_new, "create a statement file from a template")
    s.add_argument("kind", choices=KINDS)
    s.add_argument("id")
    s.add_argument("--title")
    s.add_argument("--uses", help="comma-separated ids")
    s.add_argument("--source", help="for a cited statement")

    s = add("check", cmd_check, "is the record well-formed? (runs before every commit)")
    s.add_argument("--strict", action="store_true", help="warnings fail too")
    s.add_argument("--quiet", action="store_true", help="errors only")

    s = add("packet", cmd_packet, "what a reviewer of this statement reads, and how to report")
    s.add_argument("id")

    s = add("review", cmd_review, "record a review, or have another agent program review blind (--via)")
    s.add_argument("id")
    s.add_argument("--verdict", choices=evidence.REVIEW_VERDICTS)
    s.add_argument("--by", help="who reviewed (a name or a role)")
    s.add_argument("--report", help="the report as a Markdown file, or - for standard input")
    s.add_argument("--read", metavar="CODE", help="the code of the packet that was read (the packet names it): "
                   "the review is taken only if the text is still that one")
    s.add_argument("--model", help="the reviewer's model, for the record")
    s.add_argument("--via", metavar="HOST", help="start this agent program headless as the reviewer (claude, codex, openmath, ...)")

    s = add("verify", cmd_verify, "run the machine checks: Lean builds and computations")
    s.add_argument("ids", nargs="*")
    s.add_argument("--everything", action="store_true", help="also what is off the route to the goal")
    s.add_argument("--all", action="store_true", help="re-run every machine check from scratch, everywhere")

    s = add("sign", cmd_sign, "you, the mathematician, read a statement and sign it (or reject it)")
    s.add_argument("id")
    s.add_argument("--note")
    s.add_argument("--gap", metavar="WHY", help="the proof does not hold as written")
    s.add_argument("--false", metavar="WHY", help="the statement is false")
    s.add_argument("--yes", action="store_true", help="do not ask for confirmation")

    s = add("problem", cmd_problem, "the question: show it, or accept it as written (freezes it)")
    s.add_argument("action", choices=("show", "accept"))
    s.add_argument("--reason", help="why the question changed (needed after the first time)")

    s = add("log", cmd_log, "add to the journal, or list it")
    s.add_argument("title", nargs="?")
    s.add_argument("--dead-end", action="store_true", help="an approach that failed")
    s.add_argument("--why", help="what killed it")
    s.add_argument("--reopen-if", help="what would have to change to try it again")
    s.add_argument("--decision", action="store_true", help="something the mathematician decided")
    s.add_argument("--node", help="the statement(s) it is about, comma-separated")
    s.add_argument("--body", help="more text: a file, or - for standard input")
    s.add_argument("--last", type=int, help="when listing: how many entries")

    s = add("ask", cmd_ask, "ask the mathematician something only they can settle")
    s.add_argument("question")
    s.add_argument("--context", help="what they need to know to answer, and what each answer would do")
    s.add_argument("--node")
    s.add_argument("--blocking", action="store_true", help="an unattended run stops until this is answered")

    s = add("answer", cmd_answer, "answer a question (the mathematician's)")
    s.add_argument("id", help="the question's number in `mh status`, or its id")
    s.add_argument("text")

    s = add("search", cmd_search, "search the blueprint, the journal, refs/ and notes/")
    s.add_argument("words", nargs="+")

    s = add("view", cmd_view, "the research as one page in your browser")
    s.add_argument("--serve", action="store_true", help="serve it live on localhost; the page follows the work")
    s.add_argument("--port", type=int, default=8377)
    s.add_argument("--open", action="store_true", help="open it in the browser")
    s.add_argument("--out", help="write the page into this folder instead of .mh/view")
    s.add_argument("--single-file", action="store_true", help="one self-contained HTML file, to mail or attach")

    s = add("paper", cmd_paper, "write the blueprint as a LaTeX paper skeleton")
    s.add_argument("--out", help="the .tex file (default paper/main.tex)")
    s.add_argument("--solid-only", action="store_true", help="leave out what is not solid")
    s.add_argument("--leanblueprint", action="store_true",
                   help="write paper/blueprint/content.tex instead: the blueprint as the content file of a Lean blueprint")

    s = add("import-blueprint", cmd_import_blueprint,
            "read a Lean blueprint (the content.tex of a leanblueprint project) into statement files")
    s.add_argument("file", help="the content file, usually blueprint/src/content.tex in the Lean project")
    s.add_argument("--dry-run", action="store_true", help="write nothing; say what would be written")

    s = add("run", cmd_run, "let the agents work unattended, inside a budget")
    s.add_argument("--hours", type=float, help="stop after this many hours (default: mh.toml, 2)")
    s.add_argument("--usd", type=float, help="stop after this much money (default: mh.toml, 10)")
    s.add_argument("--cycles", type=int, help="stop after this many pieces of work")
    s.add_argument("--host", help="claude, codex, or a host from mh.toml")
    s.add_argument("--model")
    s.add_argument("--unattended", action="store_true",
                   help="let the agent run any command without asking (use inside a sandbox or a container)")
    s.add_argument("--stop", action="store_true", help="stop a run after its current cycle")

    add("doctor", cmd_doctor, "what is installed, and whether this project is in order")
    s = add("upgrade", cmd_upgrade, "refresh the agents' instructions in this project to this version")
    s.add_argument("--lean-tools", action="store_true",
                   help="also register the Lean language-server tools for agents (lean-lsp-mcp) in .mcp.json")

    s = add("hook", cmd_hook, argparse.SUPPRESS)
    s.add_argument("event", choices=("session-start", "pre-tool"))
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        try:
            project = load(Path(args.dir) if args.dir else None)
        except NotAProject:
            parser.print_help()
            return 0
        print(render_status(project, Ledger(project)))
        return 0
    try:
        return int(args.func(args) or 0)
    except (Fail, NotAProject) as e:
        print(str(e), file=sys.stderr)
        return 2
    except SystemExit as e:
        if isinstance(e.code, str):  # a refusal with its reason
            print(e.code, file=sys.stderr)
            return 2
        raise
    except BrokenPipeError:
        return 0
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    raise SystemExit(main())

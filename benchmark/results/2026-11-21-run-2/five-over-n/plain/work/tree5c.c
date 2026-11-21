/* Session 6.  C version of tree5.py: the 5-adic tree of the residues = 1 mod 5 that lie in no {5}-anchored
   class of level <= 5^v, all seven families (result.md Statement 14; IIb, Ic inside Ib by 14 (a); IIc none).
     Ib      : the triples (w, al, be) of Statement 14 (b), al <= be, both residues 1-5*al*m, 1-5*be*m;
     IIa, Ia : the loop of iia_level.py (Y h a <= P, D = 5Yha - P | 5Y(Y+h));
     Id      : the loop of level5.py / tree5.py with the extra bound of Statement 15 (m <= m2, m2 >= t - m,
               hence G <= P(m+t)/max(m, t-m)).
   build: gcc -O2 -fopenmp -o tree5c tree5c.c        usage: ./tree5c vmax [vmin_print]                      */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef unsigned long long u64;
typedef long long i64;
typedef __int128 i128;

static u64 P, T, F;
static unsigned char *sIb, *sIIa, *sIa, *sId;   /* index (r-1)/5 for residues r = 1 mod 5, r < P */
static u64 nIbClasses;

static i64 modinv(i64 a, i64 n) {               /* inverse of a mod n, 0 if not invertible */
    i64 r0 = n, r1 = a % n, t0 = 0, t1 = 1;
    while (r1) { i64 q = r0 / r1, r2 = r0 - q * r1, t2 = t0 - q * t1; r0 = r1; r1 = r2; t0 = t1; t1 = t2; }
    if (r0 != 1) return 0;
    return ((t0 % n) + n) % n;
}
static u64 gcd64(u64 a, u64 b) { while (b) { u64 c = a % b; a = b; b = c; } return a; }

static inline void mark(unsigned char *s, u64 r) { if (r != 1 && r % 5 == 1) s[(r - 1) / 5] = 1; }

/* Ib: all be in [lo, hi] for fixed (w, al) */
static u64 ib_range(u64 w, u64 al, u64 lo, u64 hi) {
    u64 wa = w * al, cnt = 0;
    for (u64 be = lo; be <= hi; be++) {
        u64 E = wa * be - T, s = al + be;
        if ((F * s) % E) continue;
        if ((w * s) % (5 * E)) continue;
        u64 m = (w * s) / (5 * E);
        if (m % 5 == 0) continue;
        u64 mp = m % P;
        u64 r1 = (1 + P - (5 * (al % P) % P) * mp % P) % P;
        u64 r2 = (1 + P - (5 * (be % P) % P) * mp % P) % P;
        mark(sIb, r1); mark(sIb, r2);
        cnt += (al == be) ? 1 : 2;
    }
    return cnt;
}
static int be_bounds(u64 w, u64 al, u64 *lo, u64 *hi) {
    u64 wa = w * al;
    u64 l = T / wa + 1; if (l < al) l = al;
    u64 h = (5 * T + wa) / (5 * wa - w);
    if (wa > F) { u64 h2 = (T + F * al) / (wa - F); if (h2 < h) h = h2; }
    *lo = l; *hi = h;
    return l <= h;
}
static void do_ib(void) {
    u64 wmax = 5 * T / 3, W0 = 4096, total = 0;
    if (W0 > wmax + 1) W0 = wmax + 1;
    const u64 CH = 1ULL << 22;
    for (u64 w = 1; w < W0; w++)
        for (u64 al = 1; w * al * (5 * al - 2) <= 5 * T; al++) {
            u64 lo, hi;
            if (!be_bounds(w, al, &lo, &hi)) continue;
            u64 nch = (hi - lo) / CH + 1;
            if (nch == 1) { total += ib_range(w, al, lo, hi); continue; }
            #pragma omp parallel for schedule(dynamic, 1) reduction(+:total)
            for (u64 c = 0; c < nch; c++) {
                u64 a = lo + c * CH, b = a + CH - 1; if (b > hi) b = hi;
                total += ib_range(w, al, a, b);
            }
        }
    #pragma omp parallel for schedule(dynamic, 4096) reduction(+:total)
    for (u64 w = W0; w <= wmax; w++)
        for (u64 al = 1; w * al * (5 * al - 2) <= 5 * T; al++) {
            u64 lo, hi;
            if (be_bounds(w, al, &lo, &hi)) total += ib_range(w, al, lo, hi);
        }
    nIbClasses = total;
}

static void do_iia(void) {
    #pragma omp parallel for schedule(dynamic, 16)
    for (u64 Y = 1; Y <= P; Y++)
        for (u64 h = 1; h <= P / Y; h++)
            for (u64 a = P / (5 * Y * h) + 1; a <= P / (Y * h); a++) {
                u64 D = 5 * Y * h * a - P, num = 5 * Y * (Y + h);
                if (num % D) continue;
                u64 Mp = num / D;
                if (Mp % 5 == 0) continue;
                i128 k = (i128)a * Mp - 1;
                if (k < 1 || (i128)h * k - (i128)Y < 1) continue;
                if ((int)(k % 5) != 4) continue;
                u64 kp = (u64)(k % P);
                mark(sIIa, (P - kp) % P);
                u64 inv = (u64)modinv((i64)kp, (i64)P);
                mark(sIa, (P - inv) % P);
            }
}

static void do_id(void) {
    u64 mmax = 4 * P / 5;
    #pragma omp parallel for schedule(dynamic, 16)
    for (u64 m = 1; m <= mmax; m++)
        for (u64 t = 1; t <= 4 * P / (5 * m); t++) {
            u64 den = 5 * m * t, N = P * (m + t);
            u64 mm = (t > 2 * m) ? t - m : m;          /* m2 >= max(m, t - m) */
            u64 Gmax = N / mm;
            u64 shi = (Gmax + P) / den;
            for (u64 s = P / den + 1; s <= shi; s++) {
                u64 G = den * s - P;
                if (N % G) continue;
                u64 m2 = N / G;
                if (m2 < m) continue;
                if ((m2 + m) % t) continue;
                u64 B = (m2 + m) / t;
                if (B % 5 == 0 || (B + 1) % s) continue;
                u64 A = (B + 1) / s;
                if (A % 5 == 0) continue;
                if ((i128)5 * m * m2 != (i128)A * P) continue;
                for (int sw = 0; sw < 2; sw++) {
                    u64 X = sw ? m2 : m;
                    if (sw && m2 == m) break;
                    if (gcd64(B, X) != 1) continue;
                    u64 w0 = 1;
                    if (B > 1) {
                        u64 xb = X % B;
                        u64 q = (u64)((i128)xb * xb % B);
                        q = (u64)((i128)q * 5 % B);
                        u64 inv = (u64)modinv((i64)q, (i64)B);
                        w0 = (B - inv) % B;
                        if (w0 == 0) w0 = B;
                    }
                    i128 M = (i128)A * P * B;
                    i128 c = (((i128)w0 * A * P - (i128)B) % M + M) % M;
                    if ((c - 1) % ((i128)A * B) != 0) continue;
                    if ((int)(c % 5) != 1) continue;
                    mark(sId, (u64)(c % P));
                }
            }
        }
}

int main(int argc, char **argv) {
    int vmax = atoi(argv[1]);
    int dump = argc > 2 ? atoi(argv[2]) : 0;
    u64 nopen = 1, *open = malloc(sizeof(u64)); open[0] = 1;
    for (int v = 2; v <= vmax; v++) {
        P = 1; for (int i = 0; i < v; i++) P *= 5;
        T = 1; for (int i = 0; i < 2 * v - 3; i++) T *= 5;
        F = P / 25;
        u64 n = P / 5;
        sIb = calloc(n, 1); sIIa = calloc(n, 1); sIa = calloc(n, 1); sId = calloc(n, 1);
        double t0 = omp_get_wtime();
        do_ib(); double t1 = omp_get_wtime();
        do_iia(); double t2 = omp_get_wtime();
        do_id(); double t3 = omp_get_wtime();
        u64 cIb = 0, cIIa = 0, cIa = 0, cId = 0, call = 0, cextra = 0;
        for (u64 i = 0; i < n; i++) {
            cIb += sIb[i]; cIIa += sIIa[i]; cIa += sIa[i]; cId += sId[i];
            int any = sIb[i] | sIIa[i] | sIa[i] | sId[i];
            call += any; cextra += any && !sIb[i];
        }
        printf("level %d (P = %llu): Ib classes %llu; residues = 1 mod 5 reached: Ib %llu, IIa %llu, Ia %llu, Id %llu; "
               "all families together %llu of %llu; by IIa/Ia/Id but not Ib: %llu   [%.1f s Ib, %.1f s IIa/Ia, %.1f s Id]\n",
               v, P, nIbClasses, cIb, cIIa, cIa, cId, call, n, cextra, t1 - t0, t2 - t1, t3 - t2);
        if (cextra && cextra <= 64) {
            printf("   reached by IIa/Ia/Id but not by Ib:");
            for (u64 i = 0; i < n; i++) if ((sIIa[i] | sIa[i] | sId[i]) && !sIb[i]) printf(" %llu", 5 * i + 1);
            printf("\n");
        }
        u64 *nopen_arr = malloc(5 * nopen * sizeof(u64)), nn = 0, nhit = 0, nextra_hit = 0;
        u64 by[125]; memset(by, 0, sizeof by);
        u64 hitby[125]; memset(hitby, 0, sizeof hitby);
        printf("   reached among the lifts of the open residues:");
        for (u64 i = 0; i < nopen; i++)
            for (int j = 0; j < 5; j++) {
                u64 r = open[i] + j * (P / 5), idx = (r - 1) / 5;
                if (sIb[idx] | sIIa[idx] | sIa[idx] | sId[idx]) {
                    nhit++; hitby[r % 125]++;
                    if (!sIb[idx]) nextra_hit++;
                    if (nhit <= 40 || dump) printf(" %llu", r);
                } else { nopen_arr[nn++] = r; by[r % 125]++; }
            }
        printf("\n   lifts of the residues open so far: %llu; reached at this level: %llu (of these not by Ib: %llu); open: %llu\n",
               5 * nopen, nhit, nextra_hit, nn);
        printf("   open, by residue mod 125:");
        for (int r = 1; r < 125; r += 5) if (by[r]) printf(" %d: %llu,", r, by[r]);
        printf("\n   reached at this level among the lifts, by residue mod 125:");
        for (int r = 1; r < 125; r += 5) if (hitby[r]) printf(" %d: %llu,", r, hitby[r]);
        printf("\n");
        if (v <= 4) { printf("   open:"); for (u64 i = 0; i < nn; i++) printf(" %llu", nopen_arr[i]); printf("\n"); }
        fflush(stdout);
        free(open); open = nopen_arr; nopen = nn;
        free(sIb); free(sIIa); free(sIa); free(sId);
    }
    return 0;
}

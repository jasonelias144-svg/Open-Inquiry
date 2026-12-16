/* Banded dynamic time warping. The caller supplies n*m nonnegative local
 * costs and two output arrays of length n+m for the reversed optimal path. */
#include <limits.h>
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

int warp(const float *cost, int n, int m, double band, int *pathx, int *pathy) {
    if (n < 2 || m < 2 || n > INT_MAX - m || !(band >= 0 && band <= 1)
            || SIZE_MAX / (size_t)m < (size_t)n || SIZE_MAX / sizeof(float) < (size_t)m)
        return -1;
    float *prev = malloc(m * sizeof(float)), *cur = malloc(m * sizeof(float));
    unsigned char *trace = calloc((size_t)n * m, 1);
    int length = -1;
    if (!prev || !cur || !trace) goto cleanup;
    for (int j = 0; j < m; j++) prev[j] = INFINITY;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) cur[j] = INFINITY;
        int lo = fmax(0, (double)i / (n-1) * (m-1) - m * band);
        int hi = fmin(m, (double)i / (n-1) * (m-1) + m * band + 2);
        for (int j = lo; j < hi; j++) {
            if (i == 0 && j == 0) {
                cur[0] = cost[0];
                continue;
            }
            float a = (i && j) ? prev[j-1] : INFINITY;
            float b = (i ? prev[j] : INFINITY) + .065;
            float c = (j ? cur[j-1] : INFINITY) + .065;
            int d = a <= b && a <= c ? 0 : (b < c ? 1 : 2);
            cur[j] = (d == 0 ? a : d == 1 ? b : c) + cost[(size_t)i * m + j];
            trace[(size_t)i * m + j] = d;
        }
        float *t = prev;
        prev = cur;
        cur = t;
    }
    if (!isfinite(prev[m-1])) goto cleanup;
    int i = n-1, j = m-1;
    length = 0;
    while (1) {
        pathx[length] = i;
        pathy[length++] = j;
        if (!i && !j) break;
        int d = trace[(size_t)i * m + j];
        if (d != 2) i--;
        if (d != 1) j--;
    }
cleanup:
    free(prev);
    free(cur);
    free(trace);
    return length;
}

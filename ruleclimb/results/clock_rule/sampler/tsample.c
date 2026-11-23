// Random isotropic rules (clock p2 + glider forced as in Life); evolve a seed pattern,
// require it to settle to p1/p2 inside the grid, count isolated clocks.
// usage: tsample NRULES SEED MINCLOCKS [rle-cells as "x,y;x,y;..."]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "tables.h"
#define N 160
#define GMAX 600
#define PMAX 900
static uint64_t s;
static uint64_t rnd(void){ s ^= s<<13; s ^= s>>7; s ^= s<<17; return s; }
static unsigned char A[3][N][N];
static unsigned char tab[512];
static int lab[N][N];
int main(int argc, char **argv){
    long nr = atol(argv[1]); s = strtoull(argv[2],0,10)*2654435761ULL+88172645463325252ULL;
    int minc = atoi(argv[3]);
    int sx[64], sy[64], ns = 0;
    const char *seed = argc > 4 ? argv[4] : "0,0;1,0;2,0;1,1";
    for (const char *q = seed; *q; ){ sscanf(q, "%d,%d", &sx[ns], &sy[ns]); ns++; q = strchr(q, ';'); if(!q) break; q++; }
    for (long r = 0; r < nr; r++){
        double d = 0.15 + 0.5*(rnd()%1000)/1000.0;
        int cv[102];
        for (int c = 0; c < 102; c++) cv[c] = FORCED[c] >= 0 ? FORCED[c] : ((rnd()%1000) < d*1000);
        for (int i = 0; i < 512; i++) tab[i] = cv[CMAP[i]];
        memset(A, 0, sizeof A);
        for (int k = 0; k < ns; k++) A[0][N/2+sy[k]][N/2+sx[k]] = 1;
        int x0 = N/2-2, x1 = N/2+8, y0 = N/2-2, y1 = N/2+8, ok = 0, g;
        for (g = 1; g <= GMAX; g++){
            unsigned char (*P)[N] = A[(g-1)%3], (*Q)[N] = A[g%3];
            memset(Q, 0, N*N);
            int pop = 0, nx0 = N, nx1 = -1, ny0 = N, ny1 = -1;
            for (int y = y0-1; y <= y1+1; y++) for (int x = x0-1; x <= x1+1; x++){
                int n = P[y-1][x-1]<<8 | P[y-1][x]<<7 | P[y-1][x+1]<<6 | P[y][x-1]<<5 | P[y][x]<<4
                      | P[y][x+1]<<3 | P[y+1][x-1]<<2 | P[y+1][x]<<1 | P[y+1][x+1];
                if (tab[n]){ Q[y][x] = 1; pop++; if(x<nx0)nx0=x; if(x>nx1)nx1=x; if(y<ny0)ny0=y; if(y>ny1)ny1=y; }
            }
            if (pop == 0 || pop > PMAX || nx0 < 3 || ny0 < 3 || nx1 > N-4 || ny1 > N-4) break;
            x0 = nx0; x1 = nx1; y0 = ny0; y1 = ny1;
            if (g >= 2 && !memcmp(Q, A[(g-2)%3], N*N)){ ok = 1; break; }
        }
        if (!ok) continue;
        unsigned char (*F)[N] = A[g%3];
        // clusters, Chebyshev gap <= 2
        memset(lab, 0, sizeof lab);
        static int st[N*N][2]; int nl = 0, clocks = 0, objs = 0, pop = 0;
        for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) if (F[y][x] && !lab[y][x]){
            int sp = 0, cnt = 0, bx0 = x, bx1 = x, by0 = y, by1 = y; lab[y][x] = ++nl; st[sp][0]=x; st[sp][1]=y; sp++;
            while (sp){ sp--; int cx = st[sp][0], cy = st[sp][1]; cnt++;
                if(cx<bx0)bx0=cx; if(cx>bx1)bx1=cx; if(cy<by0)by0=cy; if(cy>by1)by1=cy;
                for (int dy=-2; dy<=2; dy++) for (int dx=-2; dx<=2; dx++){ int ux=cx+dx, uy=cy+dy;
                    if (F[uy][ux] && !lab[uy][ux]){ lab[uy][ux]=nl; st[sp][0]=ux; st[sp][1]=uy; sp++; } } }
            objs++; pop += cnt;
            if (cnt == 6 && bx1-bx0 == 3 && by1-by0 == 3){
                unsigned m = 0; for (int j=0;j<4;j++) for (int i=0;i<4;i++) if (F[by0+j][bx0+i]) m |= 1u<<(j*4+i);
                for (int k=0;k<NCLK;k++) if (CLK[k]==m) clocks++;
            }
        }
        if (clocks >= minc){
            printf("%d %d %d %d ", clocks, objs, pop, g);
            for (int c = 0; c < 102; c++) putchar('0'+cv[c]);
            putchar('\n');
        }
    }
    return 0;
}

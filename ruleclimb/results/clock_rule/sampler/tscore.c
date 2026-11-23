// Read 102-bit class strings (last field per line) on stdin; for each: total clocks from a fixed
// set of small seeds + 200 random 5x5 half-density soups; settled fraction of those soups.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "tables.h"
#define N 160
#define GMAX 600
#define PMAX 900
static unsigned char A[3][N][N], tab[512]; static int lab[N][N]; static int st[N*N][2];
// returns clocks (>=0) if settled to p1/p2 in grid, -1 otherwise
static int sim(int ns, int *sx, int *sy){
    memset(A, 0, sizeof A);
    for (int k = 0; k < ns; k++) A[0][N/2+sy[k]][N/2+sx[k]] = 1;
    int x0=N/2-2,x1=N/2+8,y0=N/2-2,y1=N/2+8,g;
    for (g = 1; g <= GMAX; g++){
        unsigned char (*P)[N]=A[(g-1)%3], (*Q)[N]=A[g%3]; memset(Q,0,N*N);
        int pop=0,nx0=N,nx1=-1,ny0=N,ny1=-1;
        for (int y=y0-1;y<=y1+1;y++) for (int x=x0-1;x<=x1+1;x++){
            int n=P[y-1][x-1]<<8|P[y-1][x]<<7|P[y-1][x+1]<<6|P[y][x-1]<<5|P[y][x]<<4|P[y][x+1]<<3|P[y+1][x-1]<<2|P[y+1][x]<<1|P[y+1][x+1];
            if(tab[n]){Q[y][x]=1;pop++;if(x<nx0)nx0=x;if(x>nx1)nx1=x;if(y<ny0)ny0=y;if(y>ny1)ny1=y;}
        }
        if (pop==0) return 0;
        if (pop>PMAX||nx0<3||ny0<3||nx1>N-4||ny1>N-4) return -1;
        x0=nx0;x1=nx1;y0=ny0;y1=ny1;
        if (g>=2 && !memcmp(Q,A[(g-2)%3],N*N)) break;
    }
    if (g > GMAX) return -1;
    unsigned char (*F)[N]=A[g%3]; memset(lab,0,sizeof lab); int nl=0,clocks=0;
    for (int y=y0;y<=y1;y++) for (int x=x0;x<=x1;x++) if(F[y][x]&&!lab[y][x]){
        int sp=0,cnt=0,bx0=x,bx1=x,by0=y,by1=y; lab[y][x]=++nl; st[sp][0]=x;st[sp][1]=y;sp++;
        while(sp){sp--;int cx=st[sp][0],cy=st[sp][1];cnt++;
            if(cx<bx0)bx0=cx;if(cx>bx1)bx1=cx;if(cy<by0)by0=cy;if(cy>by1)by1=cy;
            for(int dy=-2;dy<=2;dy++)for(int dx=-2;dx<=2;dx++){int ux=cx+dx,uy=cy+dy;
                if(F[uy][ux]&&!lab[uy][ux]){lab[uy][ux]=nl;st[sp][0]=ux;st[sp][1]=uy;sp++;}}}
        if(cnt==6&&bx1-bx0==3&&by1-by0==3){unsigned m=0;
            for(int j=0;j<4;j++)for(int i=0;i<4;i++)if(F[by0+j][bx0+i])m|=1u<<(j*4+i);
            for(int k=0;k<NCLK;k++)if(CLK[k]==m)clocks++;}
    }
    return clocks;
}
static const char *SEEDS[] = {"1,0;2,0;0,1;1,1;1,2","0,0;0,1;0,2;1,2","0,0;1,0;0,1;1,1;0,2","0,0;1,0;1,1;2,1;3,1",
 "0,0;1,0;2,0;3,0;1,1","0,0;0,1;0,2;0,3;1,3","0,0;0,1;1,1;2,1;2,2","1,0;2,0;0,1;1,1;1,2","0,0;1,0;2,0;1,1",
 "0,0;1,0;2,0;0,1;2,1;0,2;2,2","1,0;2,0;0,1;1,1;2,1;1,2","0,0;1,0;2,0","0,0;1,0;0,1;1,1;2,2"};
int main(void){
    char line[1024]; int nseed = sizeof SEEDS / sizeof *SEEDS;
    while (fgets(line, sizeof line, stdin)){
        char *b = strrchr(line, ' '); b = b ? b+1 : line; if (strlen(b) < 102) continue;
        for (int i=0;i<512;i++) tab[i] = b[CMAP[i]]-'0';
        int sx[32], sy[32]; printf("seeds:");
        int tot = 0;
        for (int s=0;s<nseed;s++){ int ns=0; for(const char*q=SEEDS[s];q;){sscanf(q,"%d,%d",&sx[ns],&sy[ns]);ns++;q=strchr(q,';');if(q)q++;}
            int c = sim(ns,sx,sy); printf(" %d", c); if (c>0) tot += c; }
        uint64_t r = 12345; int sc = 0, settled = 0;
        for (int t=0;t<300;t++){ int ns=0;
            for(int y=0;y<5;y++)for(int x=0;x<5;x++){r^=r<<13;r^=r>>7;r^=r<<17; if(r&1){sx[ns]=x;sy[ns]=y;ns++;}}
            int c = sim(ns,sx,sy); if (c>=0){settled++; sc+=c;} }
        printf(" | seedclocks %d soupclocks %d settled %d %.*s\n", tot, sc, settled, 102, b);
    }
}

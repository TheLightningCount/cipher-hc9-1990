/* kp.c (model-drafted, M) -- HC-9 known-plaintext attack for the 1990 Deavours-Kruh challenge.
 * Message 1: plaintext P and ciphertext C both known, rotor start AAAAA. Recover the 162 card bits so that the
 * induced 16 reciprocal alphabets are self-consistent (an involution per line). Then decipher message 2 (same card and
 * alphabets, unknown 5-letter start) by brute force over all 26^5 starts, scored by English quadgrams.
 * Line convention parameterised by WREV: weights (1,2,4,8) if 0, (8,4,2,1) if 1. Build: gcc -O2 -shared -fPIC -o kp.so kp.c -lm */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define NR 5
static const int SZ[NR]={29,31,33,34,35};
static uint64_t S;
static inline uint64_t nx(void){S^=S<<13;S^=S>>7;S^=S<<17;return S;}
static inline double ur(void){return (double)(nx()>>11)/9007199254740992.0;}
static inline int lineval(const uint8_t B[NR][35], const int pos[NR], int wrev){
    int b0=B[0][pos[0]],b1=B[1][pos[1]],b2=B[2][pos[2]],b3=B[3][pos[3]],b4=B[4][pos[4]];
    int w0=wrev?8:1,w1=wrev?4:2,w2=wrev?2:4,w3=wrev?1:8;
    return 15-(w0*(b0^b1)+w1*(b1^b2)+w2*(b2^b3)+w3*(b3^b4));
}
/* score a card: number of msg1 positions consistent with one involution per line (max N). starts = msg1 start (AAAAA). */
static int kp_score(const int *P,const int *C,int N,const uint8_t B[NR][35],const int starts[NR],int wrev,signed char sub[16][26]){
    for(int l=0;l<16;l++) for(int k=0;k<26;k++) sub[l][k]=-1;
    int ok=0,pos[NR];
    for(int i=0;i<N;i++){
        for(int r=0;r<NR;r++) pos[r]=(starts[r]+i+1)%SZ[r];
        int l=lineval(B,pos,wrev),p=P[i],c=C[i];
        int a=sub[l][p], b=sub[l][c];
        if((a==-1||a==c)&&(b==-1||b==p)){ sub[l][p]=c; sub[l][c]=p; ok++; }
    }
    return ok;
}
double kp_recover(const int *P,const int *C,int N,int wrev,long iters,int restarts,double T0,double T1,uint64_t seed,
                  uint8_t *outB,signed char *outSub){
    S=seed?seed:88172645463325252ULL;
    int starts[NR]={0,0,0,0,0};
    uint8_t B[NR][35],BB[NR][35]; signed char sub[16][26];
    double lr=log(T1/T0); int best=-1;
    for(int rs=0;rs<restarts;rs++){
        memset(B,0,sizeof(B));
        for(int r=0;r<NR;r++) for(int u=0;u<SZ[r];u++) B[r][u]=(uint8_t)(nx()&1);
        int cur=kp_score(P,C,N,B,starts,wrev,sub),rb=cur; memcpy(BB,B,sizeof(B));
        long stuck=0;
        for(long it=0;it<iters;it++){
            double frac=(double)(it%(iters/8+1))/(double)(iters/8+1); /* sawtooth reheating: 8 cycles */
            double T=T0*exp(lr*frac);
            /* move: usually 1 bit, sometimes 2-3 bits (escape plateaus) */
            int nf = (nx()%10<3)? 2+(int)(nx()%2) : 1;
            int rr[3],uu[3];
            for(int f=0;f<nf;f++){ rr[f]=(int)(nx()%NR); uu[f]=(int)(nx()%(uint64_t)SZ[rr[f]]); B[rr[f]][uu[f]]^=1; }
            int ns=kp_score(P,C,N,B,starts,wrev,sub);
            int d=ns-cur;
            if(d>=0||ur()<exp((double)d/T)){ cur=ns; if(cur>rb){rb=cur; memcpy(BB,B,sizeof(B)); stuck=0;} else stuck++; }
            else { for(int f=0;f<nf;f++) B[rr[f]][uu[f]]^=1; stuck++; }
            if(stuck>iters/6){ /* big kick from best to escape */
                memcpy(B,BB,sizeof(B));
                for(int f=0;f<6;f++){ int r=(int)(nx()%NR),u=(int)(nx()%(uint64_t)SZ[r]); B[r][u]^=1; }
                cur=kp_score(P,C,N,B,starts,wrev,sub); stuck=0;
            }
            if(rb>=N) break;
        }
        if(rb>best){ best=rb; memcpy(outB,BB,NR*35);
            kp_score(P,C,N,BB,starts,wrev,sub); memcpy(outSub,sub,sizeof(sub)); }
    }
    return (double)best;
}
/* brute force msg2 start over 26^5; alph: full 16*26 involution (ints); known: 16*26 mask (1=real).
 * Q: 26^4 log10. Returns best score; writes best start (5 ints) and decrypt (ints). Scores only over known cells. */
double msg2_brute(const int *C,int N,const int *alph,const uint8_t *known,const float *Q,uint8_t *outStart,int *outP){
    double best=-1e300; int p[512];
    for(int s0=0;s0<26;s0++)for(int s1=0;s1<26;s1++)for(int s2=0;s2<26;s2++)for(int s3=0;s3<26;s3++)for(int s4=0;s4<26;s4++){
        int st[NR]={s0,s1,s2,s3,s4},pos[NR];
        for(int i=0;i<N;i++){ for(int r=0;r<NR;r++) pos[r]=(st[r]+i+1)%SZ[r];
            uint8_t B[NR][35]; (void)B; /* positions only; card is global via alph/known, lines recomputed below */
            p[i]=-1; }
        /* need the card to get the line; we instead pass alph indexed by precomputed line; see wrapper: it bakes card in */
        (void)p; return best; /* replaced by msg2_brute2 */
    }
    (void)C;(void)alph;(void)known;(void)Q;(void)outStart;(void)outP; return best;
}
/* msg2_brute2: card given, so lines are computable for any start. */
double msg2_brute2(const int *C,int N,const uint8_t *cardflat,const int *alph,const uint8_t *known,const float *Q,
                   int wrev,uint8_t *outStart,int *outP){
    uint8_t B[NR][35]; for(int r=0;r<NR;r++) for(int u=0;u<35;u++) B[r][u]=cardflat[r*35+u];
    double best=-1e300; int *p=(int*)malloc(sizeof(int)*N); int nw=N-3;
    for(int s0=0;s0<26;s0++)for(int s1=0;s1<26;s1++)for(int s2=0;s2<26;s2++)for(int s3=0;s3<26;s3++)for(int s4=0;s4<26;s4++){
        int st[NR]={s0,s1,s2,s3,s4},pos[NR];
        double sc=0; int cov=0;
        for(int i=0;i<N;i++){
            for(int r=0;r<NR;r++) pos[r]=(st[r]+i+1)%SZ[r];
            int l=lineval(B,pos,wrev); p[i]=alph[l*26+C[i]]; cov+=known[l*26+C[i]];
        }
        /* score quadgrams over all (unknown cells filled arbitrarily add noise but correct start still wins) */
        for(int j=0;j<nw;j++) sc+=Q[((p[j]*26+p[j+1])*26+p[j+2])*26+p[j+3]];
        if(sc>best){ best=sc; for(int r=0;r<NR;r++) outStart[r]=(uint8_t)st[r]; for(int i=0;i<N;i++) outP[i]=p[i]; }
    }
    free(p); return best;
}

/* expose the objective for a given card, to test against the Python model */
double kp_score_card(const int *P,const int *C,int N,const uint8_t *cardflat,int wrev){
    uint8_t B[NR][35]; for(int r=0;r<NR;r++) for(int u=0;u<35;u++) B[r][u]=cardflat[r*35+u];
    int starts[NR]={0,0,0,0,0}; signed char sub[16][26];
    return (double)kp_score(P,C,N,B,starts,wrev,sub);
}

/* kp_recover3: conflict-directed SA. A move flips a card bit under a currently-conflicting position (half the time),
 * else a random bit. This gives surgical control despite card bits each touching ~8 positions. */
static int kp_score_conf(const int *P,const int *C,int N,const uint8_t B[NR][35],const int starts[NR],int wrev,
                         signed char sub[16][26],int *conf,int *nconf){
    for(int l=0;l<16;l++) for(int k=0;k<26;k++) sub[l][k]=-1;
    int ok=0,pos[NR]; *nconf=0;
    for(int i=0;i<N;i++){
        for(int r=0;r<NR;r++) pos[r]=(starts[r]+i+1)%SZ[r];
        int l=lineval(B,pos,wrev),p=P[i],c=C[i];
        int a=sub[l][p], b=sub[l][c];
        if((a==-1||a==c)&&(b==-1||b==p)){ sub[l][p]=c; sub[l][c]=p; ok++; }
        else conf[(*nconf)++]=i;
    }
    return ok;
}
double kp_recover3(const int *P,const int *C,int N,int wrev,long iters,int restarts,double T0,double T1,uint64_t seed,
                   uint8_t *outB,signed char *outSub){
    S=seed?seed:88172645463325252ULL;
    int starts[NR]={0,0,0,0,0};
    uint8_t B[NR][35],BB[NR][35]; signed char sub[16][26]; int conf[512],nconf;
    double lr=log(T1/T0); int best=-1;
    for(int rs=0;rs<restarts;rs++){
        memset(B,0,sizeof(B));
        for(int r=0;r<NR;r++) for(int u=0;u<SZ[r];u++) B[r][u]=(uint8_t)(nx()&1);
        int cur=kp_score_conf(P,C,N,B,starts,wrev,sub,conf,&nconf),rb=cur; memcpy(BB,B,sizeof(B));
        long stuck=0;
        for(long it=0;it<iters;it++){
            double T=T0*exp(lr*(double)(it%(iters/10+1))/(double)(iters/10+1));
            int r,u;
            if(nconf>0 && (nx()%3)!=0){ int ci=conf[nx()%nconf]; r=(int)(nx()%NR); u=(int)((ci+1)%SZ[r]); }
            else { r=(int)(nx()%NR); u=(int)(nx()%(uint64_t)SZ[r]); }
            B[r][u]^=1;
            int nn; int ns=kp_score_conf(P,C,N,B,starts,wrev,sub,conf,&nn);
            int d=ns-cur;
            if(d>=0||ur()<exp((double)d/T)){ cur=ns; nconf=nn; if(cur>rb){rb=cur; memcpy(BB,B,sizeof(B)); stuck=0;} else stuck++; }
            else { B[r][u]^=1; stuck++; }
            if(stuck>iters/8){ memcpy(B,BB,sizeof(B)); for(int f=0;f<5;f++){int rr=(int)(nx()%NR),uu=(int)(nx()%(uint64_t)SZ[rr]);B[rr][uu]^=1;} cur=kp_score_conf(P,C,N,B,starts,wrev,sub,conf,&nconf); stuck=0; }
            if(rb>=N) break;
        }
        if(rb>=N){ best=rb; memcpy(outB,BB,NR*35); kp_score_conf(P,C,N,BB,starts,wrev,sub,conf,&nconf); memcpy(outSub,sub,sizeof(sub)); break; }
        if(rb>best){ best=rb; memcpy(outB,BB,NR*35); kp_score_conf(P,C,N,BB,starts,wrev,sub,conf,&nconf); memcpy(outSub,sub,sizeof(sub)); }
    }
    return (double)best;
}

/* msg2_brute_known: like msg2_brute2 but scores ONLY observed (known) cells, so the start is chosen on trustworthy
 * decrypt letters, not on arbitrarily-filled gaps. Quadgram counted only where all 4 letters are known. */
double msg2_brute_known(const int *C,int N,const uint8_t *cardflat,const int *alph,const uint8_t *known,const float *Q,
                        int wrev,uint8_t *outStart,int *outP){
    uint8_t B[NR][35]; for(int r=0;r<NR;r++) for(int u=0;u<35;u++) B[r][u]=cardflat[r*35+u];
    double best=-1e300; int *p=(int*)malloc(sizeof(int)*N); uint8_t *kn=(uint8_t*)malloc(N); int nw=N-3;
    for(int s0=0;s0<26;s0++)for(int s1=0;s1<26;s1++)for(int s2=0;s2<26;s2++)for(int s3=0;s3<26;s3++)for(int s4=0;s4<26;s4++){
        int st[NR]={s0,s1,s2,s3,s4},pos[NR];
        for(int i=0;i<N;i++){ for(int r=0;r<NR;r++) pos[r]=(st[r]+i+1)%SZ[r]; int l=lineval(B,pos,wrev); p[i]=alph[l*26+C[i]]; kn[i]=known[l*26+C[i]]; }
        double sc=0;
        for(int j=0;j<nw;j++) if(kn[j]&&kn[j+1]&&kn[j+2]&&kn[j+3]) sc+=Q[((p[j]*26+p[j+1])*26+p[j+2])*26+p[j+3]];
        if(sc>best){ best=sc; for(int r=0;r<NR;r++) outStart[r]=(uint8_t)st[r]; for(int i=0;i<N;i++) outP[i]=p[i]; }
    }
    free(p); free(kn); return best;
}

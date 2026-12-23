// Livre 8 · rendu en volume : triangles, tampon de profondeur, ombres portées, creux assombris, pulvérisation.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct {float x,y,z; float a[6];} P;
static void tri(int W,int H,P*p,int na,float f,float cx,float cy,int ortho,float*zb,float*att,unsigned char*mb,int m){
  float X[3],Y[3],iz[3];
  for(int i=0;i<3;i++){ if(ortho){X[i]=cx+f*p[i].x;Y[i]=cy-f*p[i].y;iz[i]=1;}else{iz[i]=1/p[i].z;X[i]=cx+f*p[i].x*iz[i];Y[i]=cy-f*p[i].y*iz[i];} }
  float A=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]); if(fabsf(A)<1e-7f)return;
  int x0=(int)ceilf(fminf(X[0],fminf(X[1],X[2]))-.5f),x1=(int)floorf(fmaxf(X[0],fmaxf(X[1],X[2]))-.5f),y0=(int)ceilf(fminf(Y[0],fminf(Y[1],Y[2]))-.5f),y1=(int)floorf(fmaxf(Y[0],fmaxf(Y[1],Y[2]))-.5f);
  if(x0<0)x0=0; if(y0<0)y0=0; if(x1>=W)x1=W-1; if(y1>=H)y1=H-1; float inv=1/A;
  for(int y=y0;y<=y1;y++){ float py=y+.5f;
    for(int x=x0;x<=x1;x++){ float px=x+.5f;
      float w1=((px-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(py-Y[0]))*inv,w2=((X[1]-X[0])*(py-Y[0])-(px-X[0])*(Y[1]-Y[0]))*inv,w0=1-w1-w2;
      if(w0<0||w1<0||w2<0)continue; float z,b0=w0,b1=w1,b2=w2;
      if(ortho) z=w0*p[0].z+w1*p[1].z+w2*p[2].z; else {float q=w0*iz[0]+w1*iz[1]+w2*iz[2]; z=1/q; b0=w0*iz[0]*z;b1=w1*iz[1]*z;b2=w2*iz[2]*z;}
      long k=(long)y*W+x; if(z>=zb[k])continue; zb[k]=z;
      if(att){float*o=att+k*6; for(int a=0;a<na;a++)o[a]=b0*p[0].a[a]+b1*p[1].a[a]+b2*p[2].a[a]; mb[k]=m;}
    }}
}
// V : repère caméra ; att0 : normale et position dans le monde
void raster(int W,int H,const float*V,const float*att0,const int*T,const unsigned char*M,int nt,float f,float cx,float cy,int ortho,float*zb,float*att,unsigned char*mb){
  const float N=.05f;
  for(int t=0;t<nt;t++){ P p[3]; int in=0;
    for(int i=0;i<3;i++){int v=T[t*3+i];p[i].x=V[v*3];p[i].y=V[v*3+1];p[i].z=V[v*3+2]; if(att)memcpy(p[i].a,att0+v*6,24); if(ortho||p[i].z>N)in++;}
    if(!in)continue;
    if(in==3){tri(W,H,p,6,f,cx,cy,ortho,zb,att,mb,M?M[t]:0);continue;}
    P q[4];int n=0; for(int i=0;i<3;i++){P*a=&p[i],*b=&p[(i+1)%3]; if(a->z>N)q[n++]=*a; if((a->z>N)!=(b->z>N)){float s=(N+1e-4f-a->z)/(b->z-a->z);P c;c.x=a->x+s*(b->x-a->x);c.y=a->y+s*(b->y-a->y);c.z=N+1e-4f;for(int k=0;k<6;k++)c.a[k]=a->a[k]+s*(b->a[k]-a->a[k]);q[n++]=c;}}
    for(int i=2;i<n;i++){P r[3]={q[0],q[i-1],q[i]};tri(W,H,r,6,f,cx,cy,ortho,zb,att,mb,M?M[t]:0);}
  }
}
static float ech(const float*o,int B,float u,float v){float a=floorf(u),b=floorf(v),s=u-a,t=v-b;int i=((int)a%B+B)%B,j=((int)b%B+B)%B,i1=(i+1)%B,j1=(j+1)%B;return (o[j*B+i]*(1-s)+o[j*B+i1]*s)*(1-t)+(o[j1*B+i]*(1-s)+o[j1*B+i1]*s)*t;}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
/* L (par lumière, 24) : 0 type (0 soleil, 1 point) ; 1-3 direction vers la lumière ou position ; 4 force ; 5 portée ; 6 carte d'ombre (-1 aucune) ; 7 douceur ; 8 f ; 9-11 origine ; 12-20 rotation ; 21 ortho ; 22 biais */
void ombrage(int W,int H,const float*zb,const float*att,const unsigned char*mb,const float*cam,float f,const float*L,int nl,const float*sm,int SW,
  const float*ramp,const float*prop,const float*amb,const float*fog,const float*bruit,const float*onde,int BN,const float*ao,float grain,unsigned char*out){
  static const float pd[16][2]={{-.94,-.4},{.94,-.77},{-.09,-.93},{.34,.29},{-.91,.45},{-.81,-.88},{-.38,.28},{.97,.76},{.44,-.98},{.54,-.47},{-.26,-.42},{.79,.19},{-.24,1.},{-.81,.91},{.2,.79},{.14,-.14}};
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){ long k=(long)y*W+x; float nz=bruit[(y%BN)*BN+x%BN]; float*F=(float*)fog;
    if(zb[k]>1e8f){ float g=cl(floorf((float)y/H*5+(onde[(y%BN)*BN+x%BN]-.5f)*.9f+(nz-.5f)*.45f+.5f)/5,0,1); for(int c=0;c<3;c++)out[k*3+c]=(unsigned char)(F[4+c]+(F[8+c]-F[4+c])*g); continue;}
    const float*a=att+k*6; float n[3]={a[0],a[1],a[2]},l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]+1e-12f); for(int i=0;i<3;i++)n[i]*=l;
    float v[3]={cam[0]-a[3],cam[1]-a[4],cam[2]-a[5]};l=1/sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]+1e-12f);for(int i=0;i<3;i++)v[i]*=l;
    if(n[0]*v[0]+n[1]*v[1]+n[2]*v[2]<0)for(int i=0;i<3;i++)n[i]=-n[i];
    int m=mb[k]; const float*pr=prop+m*4; float A=ao[k]; float e=(amb[0]+amb[1]*(.5f+.5f*n[1])+amb[2]*(.5f+.5f*(n[0]*v[2]-n[2]*v[0])))*A; float sp=0;
    for(int i=0;i<nl;i++){ const float*q=L+i*24; float d[3],at=1;
      if(q[0]<.5f){d[0]=q[1];d[1]=q[2];d[2]=q[3];} else {d[0]=q[1]-a[3];d[1]=q[2]-a[4];d[2]=q[3]-a[5];float r=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-6f;for(int j=0;j<3;j++)d[j]/=r;at=1/(1+(r/q[5])*(r/q[5]));}
      float nd=n[0]*d[0]+n[1]*d[1]+n[2]*d[2],w=pr[2]; nd=(nd+w)/(1+w); if(nd<=0)continue; float s=1;
      if(q[6]>=0){ const float*S=sm+(long)q[6]*SW*SW; float w3[3]={a[3]+n[0]*q[22]-q[9],a[4]+n[1]*q[22]-q[10],a[5]+n[2]*q[22]-q[11]},c[3]; for(int r=0;r<3;r++)c[r]=q[12+r*3]*w3[0]+q[13+r*3]*w3[1]+q[14+r*3]*w3[2];
        if(c[2]>.02f){ float iz=q[21]>.5f?1:1/c[2],sx=SW*.5f+q[8]*c[0]*iz,sy=SW*.5f-q[8]*c[1]*iz; float R=q[7]*SW/1024.f; int ok=0; float ca=cosf(nz*6.28f),sa=sinf(nz*6.28f);
          for(int j=0;j<16;j++){int u=(int)(sx+R*(pd[j][0]*ca-pd[j][1]*sa)),t=(int)(sy+R*(pd[j][0]*sa+pd[j][1]*ca)); if(u<0||t<0||u>=SW||t>=SW||S[(long)t*SW+u]>c[2]-q[22]*.5f)ok++;} s=ok/16.f; } }
      e+=q[4]*nd*at*s*(.45f+.55f*A);
      if(pr[1]>0){float h[3]={d[0]+v[0],d[1]+v[1],d[2]+v[2]};float r=1/sqrtf(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]+1e-9f);float nh=(n[0]*h[0]+n[1]*h[1]+n[2]*h[2])*r;if(nh>0)sp+=(powf(nh,pr[3])>.55f?pr[1]*.8f:0)*s*at*q[4];}
    }
    /* peinture d'affiche : quatre aplats par matière, un bord un peu irrégulier, des hachures à l'entrée de l'ombre, une pulvérisation étroite */
    float ri=1-fabsf(n[0]*v[0]+n[1]*v[1]+n[2]*v[2]); e+=amb[3]*(ri>.72f?1.1f:0)*A; float lo,gy=(float)y/H; { /* la matière tient à la surface : elle suit l'objet, pas l'écran */ float X=fabsf(n[0]),Y=fabsf(n[1]),Z=fabsf(n[2]),p0,p1; if(Y>=X&&Y>=Z){p0=a[3];p1=a[5];}else if(X>=Z){p0=a[5];p1=a[4];}else{p0=a[3];p1=a[4];} float l2=log2f(cl(zb[k]*1000/(f/(H/1360.f)),.05f,900)),fl=floorf(l2),fr=l2-fl,s0=430/exp2f(fl); lo=ech(onde,BN,p0*s0,p1*s0)*(1-fr)+ech(onde,BN,p0*s0*.5f,p1*s0*.5f)*fr; } const float*rp; float fo=cl((zb[k]-F[0])/(F[1]-F[0]+1e-6f),0,1);
    if(pr[0]>0){rp=ramp+m*15+6;fo=0;}
    else { float u=e*4+(lo-.5f)*.34f+(nz-.5f)*grain*.42f; int i0; float hq=(x*.62f+y*.78f)*F[16]; hq-=floorf(hq);
      if(u<.92f)i0=0; else if(u<1.62f)i0=1; else if(u<1.98f)i0=hq<.46f?1:2; else if(u<2.95f)i0=2; else if(u<3.95f+(sp>.3f?-.6f:0))i0=3; else i0=4; rp=ramp+m*15+i0*3;
      fo=floorf(fo*5+(lo-.5f)*.5f+(nz-.5f)*.35f+.5f)/5; fo=cl(fo,0,1)*F[2]; }
    float gg=cl(floorf(gy*4+(lo-.5f)*.9f+(nz-.5f)*.25f+.5f)/4,0,1); for(int c=0;c<3;c++){float fc=F[4+c]+(F[8+c]-F[4+c])*gg; out[k*3+c]=(unsigned char)(rp[c]+(fc-rp[c])*fo);} }
}
void creux(int W,int H,const float*zb,const float*att,float f,float rad,const float*bruit,int BN,float force,float*ao){
  for(int y=0;y<H;y+=2)for(int x=0;x<W;x+=2){ long k=(long)y*W+x; float z=zb[k],r=1; if(z<1e8f){ float R=cl(rad*f/z,2,90),o=0; float an=bruit[((y/2)%BN)*BN+(x/2)%BN]*6.28f;
      const float*a=att+k*6; float nx=a[0],ny=a[1],nn=a[2],l=1/sqrtf(nx*nx+ny*ny+nn*nn+1e-12f); nx*=l;ny*=l;nn*=l; int n=0;
      for(int i=0;i<14;i++){float t=an+i*2.4f,q=R*sqrtf((i+.5f)/14); int u=x+(int)(q*cosf(t)),v=y+(int)(q*sinf(t)); if(u<0||v<0||u>=W||v>=H)continue; n++; long j=(long)v*W+u; if(zb[j]>1e8f)continue; const float*b=att+j*6; float d[3]={b[3]-a[3],b[4]-a[4],b[5]-a[5]},D=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-6f; float c=fabsf(D)>0?(d[0]*nx+d[1]*ny+d[2]*nn)/D:0; if(zb[j]>z+.0f&&c<0)continue; if(c>.12f)o+=(c-.12f)*cl(1.6f-D/rad,0,1);} r=cl(1-force*o/(n+1),.12f,1);} 
    ao[k]=r; if(x+1<W)ao[k+1]=r; if(y+1<H){ao[k+W]=r;if(x+1<W)ao[k+W+1]=r;} }
}

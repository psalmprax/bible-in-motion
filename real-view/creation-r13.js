/* Genesis creation: original procedural camera, sky scattering, heightfield ocean
 * and island terrain. No third-party footage, and no depiction of God as a body.
 * The five plates are deterministic live 3D views, not color filters over old art.
 * A low-cost, locally rendered poster is used if WebGL2 is unavailable. */
const CreationR13 = (()=>{
 const scenes=[
 ['creation-deep','The deep','And the earth was without form, and void; and darkness was upon the face of the deep.','Genesis 1:2',0],
 ['creation-light','Let there be light','And God said, Let there be light: and there was light.','Genesis 1:3',1],
 ['creation-land','Let the dry land appear','And God said, Let the waters under the heaven be gathered together unto one place, and let the dry land appear: and it was so.','Genesis 1:9',2],
 ['creation-green','Let the earth bring forth grass','And God said, Let the earth bring forth grass, the herb yielding seed, and the fruit tree yielding fruit after his kind …','Genesis 1:11',3],
 ['creation-lights','Lights in the firmament','And God made two great lights; the greater light to rule the day, and the lesser light to rule the night: he made the stars also.','Genesis 1:16',4]
 ];
 const core=`#version 300 es
precision highp float;out vec4 o;uniform vec2 R;uniform float T,F,tod;
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
float fb(vec2 p){float s=0.,w=.52;mat2 a=mat2(.8,.6,-.6,.8);for(int i=0;i<5;i++){s+=w*noise(p);p=a*p*2.08+3.1;w*=.49;}return s;}
float luma(vec3 x){return dot(x,vec3(.2126,.7152,.0722));}
vec3 tonemap(vec3 x){x*=1.28;return pow(clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.),vec3(.4545));}
float cloud(vec2 p){return smoothstep(.35,.68,fb(p));}
float stars(vec3 d){vec2 p=vec2(atan(d.x,d.z),asin(d.y))*180.;vec2 a=floor(p),q=fract(p)-.5;float v=hash(a);return step(.996,v)*exp(-dot(q,q)*22.)*(.25+3.*pow(v,24.));}
vec3 sky(vec3 d,vec3 sun,float light,float night,float time,bool direct){
 float up=max(d.y,0.),h=pow(1.-up,4.),mu=max(dot(d,sun),0.);
 vec3 zen=mix(vec3(.002,.006,.014),vec3(.065,.19,.39),light),hor=mix(vec3(.035,.045,.080),vec3(.32,.23,.15),light);
 vec3 c=mix(zen,hor,h)+vec3(1.,.51,.19)*light*(.34*pow(mu,14.)+2.7*pow(mu,180.));
 // noisy, spatial cloud layers sampled at finite altitude, not screen translation
 if(up>.015){vec2 p=d.xz/(up+.07);vec2 q=p*.57+vec2(time*.013,-time*.009);float a=cloud(q),b=cloud(q+sun.xz*.19);float farf=smoothstep(.025,.15,up);vec3 cc=mix(vec3(.012,.019,.04),vec3(.12,.17,.22),light)*(1.+a*.22);cc+=max(0.,a-b)*vec3(1.45,.65,.23)*light;cc+=light*vec3(.31,.28,.24)*pow(mu,8.);c=mix(c,cc,clamp(a*1.35*farf,0.,.94));}
 if(direct)c+=light*vec3(8.,4.1,1.4)*smoothstep(.99945,.99978,mu);
 if(night>.001&&up>.02){c+=night*stars(d)*vec3(.8,1.,1.4);vec3 moon=normalize(vec3(-.13,.30,.95));float z=dot(d,moon);float disc=smoothstep(.99934,.99947,z);vec3 dx=normalize(cross(moon,vec3(0,1,0))),dy=cross(dx,moon);vec2 p=vec2(dot(d,dx),dot(d,dy))/.033;float shade=smoothstep(-.45,-.18,p.x);float cr=.70+.30*fb(p*7.);c+=disc*shade*cr*vec3(.60,.72,.92)*night; c+=night*.075*pow(max(z,0.),150.)*vec3(.6,.75,1.);}
 return c;
}
// Finite surface in world metres. The same coherent Fourier wave field drives
// intersection and normals, giving perspective-correct specular movement.
float wave(vec2 p,float t){p+=vec2(.8*noise(p*.23),1.2*noise(p*.17));return .15*sin(dot(p,vec2(.91,.43))*1.40+t*1.3)+.095*sin(dot(p,vec2(-.43,.90))*2.45-t*1.72)+.055*sin(dot(p,vec2(.35,.94))*4.2+t*2.23)+.026*sin(dot(p,vec2(-.88,.47))*8.6-t*2.9)+.013*sin(dot(p,vec2(.81,.59))*15.7+t*3.5);}
vec2 slope(vec2 p,float t){p+=vec2(.8*noise(p*.23),1.2*noise(p*.17));return .15*1.4*vec2(.91,.43)*cos(dot(p,vec2(.91,.43))*1.4+t*1.3)+.095*2.45*vec2(-.43,.90)*cos(dot(p,vec2(-.43,.90))*2.45-t*1.72)+.055*4.2*vec2(.35,.94)*cos(dot(p,vec2(.35,.94))*4.2+t*2.23)+.026*8.6*vec2(-.88,.47)*cos(dot(p,vec2(-.88,.47))*8.6-t*2.9)+.013*15.7*vec2(.81,.59)*cos(dot(p,vec2(.81,.59))*15.7+t*3.5);}
float island(vec2 p){
 // Broad asymmetric mountain masses first; subordinate erosion detail cannot
 // dominate their silhouette. The vegetated beat introduces a nearer shore.
 vec2 a=(p-vec2(-27.,57.))/vec2(23.,31.),b=(p-vec2(35.,90.))/vec2(30.,46.),c=(p-vec2(-1.,145.))/vec2(67.,36.);
 float main=max(max(exp(-dot(a,a))*14.,exp(-dot(b,b))*24.),exp(-dot(c,c))*33.);
 float r=.76+.24*noise(p*.035+6.);float erosion=.65*fb(p*.16)-.35;
 if(GREEN>.5){vec2 q=(p-vec2(-11.,18.))/vec2(13.,31.);main=max(main,exp(-dot(q,q))*5.9);}
 return main*r-3.1+erosion*min(3.,main*.18)+.13*noise(p*.9);
}
vec4 terrain(vec3 ro,vec3 rd,vec3 sun,float light,float green,float time,float stop){
 float dist=0.,pd=0.;vec3 p=ro;bool hit=false;
 for(int i=0;i<190;i++){p=ro+rd*dist;float y=p.y-island(p.xz);if(y<0.){hit=true;break;}pd=dist;dist+=clamp(y*.66,.9,4.7);if(dist>stop)return vec4(-1.);}
 if(!hit)return vec4(-1.);
 float a=pd,b=dist;for(int i=0;i<6;i++){float m=(a+b)*.5;vec3 q=ro+rd*m;if(q.y>island(q.xz))a=m;else b=m;}dist=(a+b)*.5;p=ro+rd*dist;if(p.y<.03)return vec4(-1.);
 float ep=.16;vec3 N=normalize(vec3(island(p.xz-vec2(ep,0))-island(p.xz+vec2(ep,0)),2.*ep,island(p.xz-vec2(0,ep))-island(p.xz+vec2(0,ep))));
 float stone=fb(p.xz*.75),soil=fb(p.xz*.22),flora=smoothstep(.40,.64,soil)*smoothstep(.32,.80,N.y)*green;
 vec3 earth=mix(vec3(.045,.033,.024),vec3(.22,.15,.095),stone),plants=mix(vec3(.012,.036,.012),vec3(.11,.18,.035),stone);vec3 col=mix(earth,plants,flora);col=mix(vec3(.42,.34,.22),col,smoothstep(.04,1.4,p.y));
 float sunl=max(dot(N,sun),0.),ao=.55+.45*N.y;col*=ao*(.19+.23*light+sunl*light*1.65);col+=pow(max(dot(N,sun),0.),12.)*vec3(.028,.023,.014)*light;
 float haze=1.-exp(-dist*.0035);return vec4(mix(col,sky(normalize(vec3(rd.x,.035,rd.z)),sun,light,0.,time,false),haze*.32),dist);
}
vec3 ocean(vec3 ro,vec3 rd,vec3 sun,float light,float night,float time,float d){
 vec3 p=ro+rd*d;for(int i=0;i<4;i++){float w=wave(p.xz,time);float err=p.y-w;vec2 sl=slope(p.xz,time);float g=rd.y-dot(rd.xz,sl);if(abs(g)<.03)g=-.03;float ds=clamp(err/g,-d*.035,d*.035);d=max(.1,d-ds*.48);p=ro+rd*d;}
 vec2 sl=slope(p.xz,time);float fade=1./(1.+d*.032);vec3 N=normalize(vec3(-sl.x*fade,1.,-sl.y*fade));float ct=max(.0,dot(-rd,N));float fres=.025+.975*pow(1.-ct,5.);vec3 ref=reflect(rd,N);ref.y=max(.008,ref.y);vec3 reflection=sky(normalize(ref),sun,light,night,time,false);
 vec3 body=mix(vec3(.002,.014,.026),vec3(.018,.075,.093),light)*(.68+.32*noise(p.xz*.4));vec3 c=mix(body,reflection,.10+.65*fres);
 vec3 halfv=normalize(sun-rd);float spec=pow(max(dot(N,halfv),0.),145.);float rough=pow(max(dot(normalize(mix(N,vec3(0,1,0),.55)),halfv),0.),48.);c+=vec3(1.2,.72,.33)*(spec*.28+rough*.10)*light;
 float crest=smoothstep(.26,.35,wave(p.xz,time))*smoothstep(.60,.83,fb(p.xz*1.2+time*.12));c+=crest*vec3(.06,.10,.12)*light*fade*.45;
 return mix(c,sky(normalize(vec3(rd.x,.005,rd.z)),sun,light,night,time,false),min(.68,1.-exp(-d*.0015)));
}
float ellipsoid(vec3 ro,vec3 rd,vec3 c,vec3 size){vec3 a=(ro-c)/size,b=rd/size;float B=dot(a,b),A=dot(b,b),C=dot(a,a)-1.,d=B*B-A*C;if(d<0.)return 1e5;float t=(-B-sqrt(d))/A;return t>0.?t:1e5;}
vec4 grove(vec3 ro,vec3 rd,vec3 sun,float time,float stop){
 float best=stop;vec3 color=vec3(-1.);
 for(int i=0;i<13;i++) {float f=float(i);vec2 p=vec2(-17.+hash(vec2(f,8.))*15.,8.+hash(vec2(f,2.))*24.);float y=island(p);if(y<.75)continue;float k=.7+hash(vec2(f,6.))*.65;
  vec3 trunk=vec3(p.x,y+1.6*k,p.y),sz=vec3(.12,1.7,.12)*k;float t=ellipsoid(ro,rd,trunk,sz);if(t<best){best=t;color=vec3(.12,.07,.029)*(.6+.4*max(sun.x,0.));}
  // Five overlapping organic canopy volumes per tree, planted in the actual mesh.
  for(int j=0;j<5;j++){float g=float(j),ang=g*2.39996323+f;vec3 q=vec3(p.x,y+(2.6+.5*sin(g))*k,p.y)+vec3(cos(ang)*.54+.045*sin(time*.8+f),.2*g,sin(ang)*.54)*k;
   vec3 size=vec3(1.05,.75,1.07)*k*(.85+.22*hash(vec2(f,g)));t=ellipsoid(ro,rd,q,size);if(t<best){best=t;vec3 hit=ro+rd*t,N=normalize((hit-q)/(size*size));float d=fb(hit.xz*4.4+hit.y*2.),sunlit=max(dot(N,sun),0.);color=mix(vec3(.018,.049,.008),vec3(.145,.245,.034),d)*(.36+1.35*sunlit);}}
 }
 return vec4(color,best);
}
void main(){
 float time=T,phase=clamp(T/8.,0.,1.),light=LIGHT,night=NIGHT;vec2 uv=(gl_FragCoord.xy-.5*R)/R.y;
 vec3 ro=vec3(-2.+CAMX+sin(time*.13)*.75,HEIGHT,-8.+time*.27);vec3 aim=normalize(vec3(DIRX,PITCH,1.));vec3 right=normalize(cross(aim,vec3(0,1,0))),up=cross(right,aim);vec3 rd=normalize(aim+uv.x*right*1.07+uv.y*up*1.07);
 vec3 sun=normalize(vec3(SUNX,SUNY,1.));vec3 c=sky(rd,sun,light,night,time,true);float dist=rd.y<-.001?max(.1,-ro.y/rd.y):400.;
 if(rd.y<-.001)c=ocean(ro,rd,sun,light,night,time,dist);
 if(LAND>.5){vec4 land=terrain(ro,rd,sun,light,GREEN,time,min(210.,dist-.1));if(land.r>=0.)c=land.rgb;if(GREEN>.5){vec4 tree=grove(ro,rd,sun,time,land.r>=0.?land.a:dist);if(tree.r>=0.)c=tree.rgb;}}
 c*=1.-.22*dot(uv,uv);c=tonemap(c);o=vec4(clamp(c+(hash(gl_FragCoord.xy)-.5)*.004,0.,1.),1.);
}`;
 const cfg=[
 ['.12','.0','0.','0.','3.8','.06','-.04','-.34','.06'],
 ['mix(.16,1.0,smoothstep(.06,.73,phase))','0.','0.','0.','3.6','.06','-.045','-.10','mix(-.022,.19,phase)'],
 ['.86','0.','1.','0.','5.2','-.06','-.09','.30','.22'],
 ['.98','0.','1.','1.','4.1','.12','-.04','-.3','.35'],
 ['.13','1.','0.','0.','3.9','-.06','.16','.24','-.06']];
 const shader=i=>{const names=['LIGHT','NIGHT','LAND','GREEN','HEIGHT','DIRX','PITCH','SUNX','SUNY'];let s=core.replace('CAMX',String(i===3?-7:0)+'.0');names.forEach((v,j)=>s=s.replaceAll(v,cfg[i][j]));return s;};
 return {scenes,shader};
})();

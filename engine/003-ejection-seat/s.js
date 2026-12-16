import * as THREE from 'three';
const {sin,cos,PI,exp,abs,min,max,sqrt,atan2,pow,hypot}=Math,V=(x,y,z=0)=>new THREE.Vector3(x,y,z);
const cl=(x,a=0,b=1)=>max(a,min(b,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},lerp=(a,b,k)=>a+(b-a)*k,fr=x=>x-Math.floor(x);
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const W=270,H=480,BLOW=-1.2,BOOM=1.2;
const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;R.autoClear=false;document.body.appendChild(R.domElement);
const S=new THREE.Scene(),C=new THREE.PerspectiveCamera(50,W/H,.1,4000);
const NOISE=`float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+17.1;a*=.5;}return s;}`;
const SUN=V(.62,.20,-.76).normalize();
// sky with a cloud deck below
const skyF=`vec3 sky(vec3 rd,vec2 off,float alt){float y=rd.y;float s=max(dot(rd,uSun),0.);
 vec3 c=mix(vec3(1.,.62,.16),vec3(1.,.22,.10),smoothstep(-.02,.07,y));c=mix(c,vec3(.62,.07,.22),smoothstep(.05,.17,y));c=mix(c,vec3(.10,.09,.48),smoothstep(.13,.36,y));c=mix(c,vec3(.015,.035,.20),smoothstep(.34,.85,y));
 c+=vec3(1.,.45,.08)*pow(s,14.)*.55;c=mix(c,vec3(1.,.95,.62),smoothstep(.9965,.9975,s));
 if(y>.03){vec2 p=rd.xz/(y+.12)*.9+off*.02;float n=fbm(p*vec2(1.1,2.3)),m=fbm(p*vec2(1.1,2.3)+vec2(.10,-.12));float k=smoothstep(.55,.60,n)*smoothstep(.03,.12,y);c=mix(c,mix(vec3(.42,.10,.42),vec3(1.,.42,.30),smoothstep(-.02,.06,n-m)),k*.9);}
 if(y<.0){float t=alt/max(-y,.002);vec2 p=rd.xz*t*.02+off;float n=fbm(p*1.3),n2=fbm(p*1.3+vec2(.16,-.2));float lit=n-n2;
  vec3 cc=mix(vec3(.16,.08,.40),vec3(.70,.14,.36),smoothstep(-.10,.0,lit));cc=mix(cc,vec3(1.,.50,.24),smoothstep(.02,.09,lit));cc=mix(cc,vec3(1.,.86,.55),smoothstep(.12,.17,lit));
  vec3 sea=mix(vec3(.02,.05,.24),vec3(.03,.16,.46),smoothstep(.40,.52,n));vec3 g=mix(sea,cc,smoothstep(.47,.50,n));float f=exp(-t*.0017);c=mix(vec3(.95,.22,.24),g,f);}
 return c;}`;
const sky=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{uSun:{value:SUN},uR:{value:V(1,0,0)},uU:{value:V(0,1,0)},uF:{value:V(0,0,-1)},uT:{value:0},uOff:{value:new THREE.Vector2()},uAlt:{value:30},uFl:{value:V(0,0,0)}},
 vertexShader:`varying vec2 q;void main(){q=position.xy;gl_Position=vec4(position.xy,1.,1.);}`,
 fragmentShader:`varying vec2 q;uniform vec3 uSun,uR,uU,uF,uFl;uniform float uT,uAlt;uniform vec2 uOff;${NOISE}${skyF}
 void main(){vec3 rd=normalize(uF+uR*q.x*uT*${(W/H).toFixed(4)}+uU*q.y*uT);gl_FragColor=vec4(sky(rd,uOff,uAlt)+uFl,1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`});
const bg=new THREE.Mesh(new THREE.PlaneGeometry(2,2),sky);bg.frustumCulled=false;bg.renderOrder=-10;S.add(bg);
{const es=new THREE.Scene(),m=new THREE.ShaderMaterial({side:THREE.BackSide,uniforms:{uSun:{value:SUN}},vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 d;uniform vec3 uSun;${NOISE}${skyF} void main(){gl_FragColor=vec4(sky(normalize(d),vec2(0.),30.)*1.1,1.);}`});es.add(new THREE.Mesh(new THREE.SphereGeometry(50,32,24),m));S.environment=new THREE.PMREMGenerator(R).fromScene(es,.02).texture;S.environmentIntensity=.75}
const key=new THREE.DirectionalLight(0xfff0d8,3.3);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.0012;key.shadow.normalBias=.02;Object.assign(key.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:80});S.add(key,key.target);
const fill=new THREE.DirectionalLight(0x9db8e8,1.0);S.add(fill,fill.target);
const Lf=new THREE.PointLight(0xff7a2a,0,0,1.6),Lr=new THREE.PointLight(0xffa050,0,0,1.6),Lb=new THREE.PointLight(0xff9a50,0,0,1.3);S.add(Lf,Lr,Lb);
// ---------- materials
const M=(c,r=.6,m=.1,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,...o});
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
const r0=rng(5);
const skin=cv(2048,1024,(x,w,h)=>{x.fillStyle='#b4bade';x.fillRect(0,0,w,h);
 for(let i=0;i<60;i++){x.fillStyle=`rgba(${r0()<.5?'40,46,54':'170,176,182'},${.04+.05*r0()})`;x.beginPath();x.ellipse(r0()*w,r0()*h,60+r0()*220,20+r0()*80,0,0,7);x.fill()}
 x.fillStyle='rgba(98,104,168,.75)';x.beginPath();x.moveTo(0,h*.12);for(let i=0;i<=20;i++)x.lineTo(i*w/20,h*(.20+.05*sin(i*1.3)));x.lineTo(w,0);x.lineTo(0,0);x.fill();
 x.strokeStyle='rgba(40,40,96,.55)';x.lineWidth=5;for(let i=1;i<26;i+=2){const X=i*w/26+r0()*14;x.beginPath();x.moveTo(X,0);x.lineTo(X,h);x.stroke()}
 for(let j=0;j<12;j++)for(let i=0;i<26;i++)if(r0()<.12){x.beginPath();x.moveTo(i*w/26,j*h/12);x.lineTo((i+1)*w/26,j*h/12);x.stroke()}
 x.fillStyle='rgba(20,24,28,.5)';
 for(let i=0;i<240;i++){const X=r0()*w,Y=r0()*h,L=20+r0()*130,g=x.createLinearGradient(X,0,X+L,0);g.addColorStop(0,`rgba(20,20,22,${.1+.18*r0()})`);g.addColorStop(1,'rgba(20,20,22,0)');x.fillStyle=g;x.fillRect(X,Y,L,1.5+r0()*4)}
 const g=x.createLinearGradient(0,0,w*.22,0);g.addColorStop(0,'rgba(30,20,50,.6)');g.addColorStop(1,'rgba(10,9,9,0)');x.fillStyle=g;x.fillRect(0,0,w*.22,h)});
const cutU={value:0},scan={value:99};
const cutMat=(base,inner)=>{const m=new THREE.MeshStandardMaterial({map:inner?null:base,color:inner?0x1b1a48:0xffffff,roughness:inner?.9:.52,metalness:inner?.2:.35,side:inner?THREE.BackSide:THREE.FrontSide});if(!inner){m.metalness=.0;m.roughness=.7}else{m.color.set(0x1b1a48);m.emissive=new THREE.Color(0x0c0b26)}
 m.onBeforeCompile=s=>{s.uniforms.uCut=cutU;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <begin_vertex>','#include <begin_vertex>\nlp=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 lp;uniform float uCut;float bx(vec2 p,vec2 c,vec2 h){vec2 d=abs(p-c)-h;return max(d.x,d.y);}')
  .replace('#include <clipping_planes_fragment>',`float dt=lp.y>.16?max(bx(lp.xz,vec2(3.72,0.),vec2(1.28,.45)),-1.):9.; if(dt<0.)discard; float dc=lp.z>0.?min(bx(lp.xy,vec2(3.62,.25),vec2(1.22,.91)),bx(lp.xy,vec2(-5.2,.05),vec2(1.25,.40))):9.; if(uCut>.5&&dc<0.)discard;`)
  .replace('#include <emissivemap_fragment>',`#include <emissivemap_fragment>\n if(uCut>.5&&dc<.035)totalEmissiveRadiance+=vec3(1.0,.95,.7)*1.6;`)};return m};
const dark=M(0x3a3a80,.7,0),metal=M(0xaeb2dc,.5,.1),blk=M(0x15142e,.8,0),suit=M(0xff7410,.8,0),vest=M(0x2a2a66,.8,0),strap=M(0x16153a,.85,0),glove=M(0x1b1a3c,.8,0),boot=M(0x15142e,.7,0),helm=M(0xffffff,.45,0),visor=M(0x0a0c10,.08,.9),rubber=M(0x191b1e,.8,0);
const add=(p,g,m,x=0,y=0,z=0,s=1)=>{const a=new THREE.Mesh(g,m);a.position.set(x,y,z);a.castShadow=a.receiveShadow=!!s;p.add(a);return a},G=p=>{const g=new THREE.Group();p&&p.add(g);return g};
const BX=(a,b,c)=>new THREE.BoxGeometry(a,b,c),CY=(a,b,h,n=20,o=false)=>new THREE.CylinderGeometry(a,b,h,n,1,o),SP=(r,a=20)=>new THREE.SphereGeometry(r,a,a*.7|0);
// loft along x
const loft=(sec,n=36,a0=0,a1=2*PI,ch=1)=>{const P=[],U=[],I=[],N=72,xs=[];const X0=sec[0][0],X1=sec.at(-1)[0];const at=x=>{for(let i=0;i<sec.length-1;i++){const a=sec[i],b=sec[i+1];if(x<=a[0]+1e-6&&x>=b[0]-1e-6){const k=(a[0]-x)/(a[0]-b[0]),p=sec[i-1]||a,q=sec[i+2]||b;return[1,2,3].map(j=>{const m0=(b[j]-p[j])/2*(i?1:1),m1=(q[j]-a[j])/2,k2=k*k,k3=k2*k;return(2*k3-3*k2+1)*a[j]+(k3-2*k2+k)*m0+(-2*k3+3*k2)*b[j]+(k3-k2)*m1})}}return sec.at(-1).slice(1)};
 for(let i=0;i<=N;i++){const x=X0+(X1-X0)*pow(i/N,1),[c,ry,rz]=at(x);for(let j=0;j<=n;j++){const a=a0+(a1-a0)*j/n;P.push(x,c+Math.sign(cos(a))*pow(abs(cos(a)),ch)*max(ry,.004),sin(a)*max(rz,.004));U.push((x+8)/16,j/n<.5?j/n*2:2-j/n*2)}}
 for(let i=0;i<N;i++)for(let j=0;j<n;j++){const a=i*(n+1)+j,b=a+n+1;I.push(a,b,a+1,b,b+1,a+1)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g};
const jet=G(S);
const FS=[[7.8,-.08,.01,.01],[7.2,-.05,.16,.24],[6.3,0,.33,.47],[5.2,.03,.50,.66],[4.2,.03,.60,.80],[3,.05,.68,.97],[1.5,.10,.72,1.12],[0,.10,.72,1.27],[-2,.06,.68,1.38],[-4,.03,.62,1.42],[-6,0,.52,1.32],[-7.0,0,.44,1.18]];const CH=1.55;
const F=loft(FS,40,0,2*PI,CH);const body=add(jet,F,cutMat(skin,0));const inner=add(jet,loft(FS.map(a=>[a[0],a[1],a[2]*.95,a[3]*.95]),40,0,2*PI,CH),cutMat(null,1),0,0,0,0);
{const r=add(jet,loft(FS.slice(0,3).map(a=>[a[0]+.004,a[1],a[2]*1.01,a[3]*1.01]),40,0,2*PI,CH),M(0x8d93c4,.7,.0))}
add(jet,CY(.012,.02,.7,8),metal,7.95,-.06,0).rotation.z=PI/2;
// F-22 airframe
const hexa=(p,m,par=jet)=>{const f=[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[2,6,7,3],[3,7,4,0]],P=[],U=[];for(const q of f)for(const k of[0,1,2,0,2,3]){const v=p[q[k]];P.push(...v);U.push((v[0]+8)/16,.3+v[1]*.2+v[2]*.05)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.computeVertexNormals();return add(par,g,m)};
const slab=(pts,t,m)=>{const s=new THREE.Shape(pts.map(a=>new THREE.Vector2(a[0],a[1])));const g=new THREE.ExtrudeGeometry(s,{depth:t,bevelEnabled:true,bevelThickness:.03,bevelSize:.05,bevelSegments:1});const p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,(p.getX(i)+8)/16,.35+p.getY(i)*.12);return new THREE.Mesh(g,m)};
const wm=M(0xffffff,.7,.0,{map:skin,side:THREE.DoubleSide}),red=M(0xe0281f,.6,0),nm=M(0x34325e,.7,.1,{side:THREE.DoubleSide});
for(const s of[1,-1]){
 const A=[[2.35,.44,.80*s],[1.95,.36,1.62*s],[1.50,-.50,1.46*s],[1.95,-.64,.74*s]],B=[[-3.4,.46,.7*s],[-3.4,.22,1.62*s],[-3.4,-.30,1.55*s],[-3.4,-.50,.7*s]];hexa([...A,...B],wm);
 const c=A.reduce((a,v)=>a.map((x,i)=>x+v[i]/4),[0,0,0]),I=A.map(v=>v.map((x,i)=>c[i]+(x-c[i])*.84+(i==0?.03:0)));hexa([...I,...I.map(v=>[v[0]-.02,v[1],v[2]])],M(0x0a0918,1,0,{side:THREE.DoubleSide}));
 const w=slab([[1.75,1.1],[-2.1,5.6],[-3.0,5.6],[-3.45,5.05],[-4.7,1.1]],.06,wm);w.rotation.x=s>0?PI/2:-PI/2;w.position.y=s>0?.05:-.01;w.castShadow=w.receiveShadow=true;jet.add(w);
 const t=slab([[-5.0,1.1],[-6.95,3.75],[-7.75,3.75],[-8.45,2.85],[-7.5,1.1]],.05,wm);t.rotation.x=s>0?PI/2:-PI/2;t.position.y=-.02;t.castShadow=true;jet.add(t);
 const fg=G(jet);fg.position.set(0,.18,1.12*s);fg.rotation.x=.49*s;const f=slab([[-3.4,0],[-5.2,2.75],[-6.5,2.75],[-7.0,1.35],[-6.7,0]],.06,wm);f.position.z=-.03;f.castShadow=true;fg.add(f);const f2=slab([[-4.81,2.14],[-5.22,2.79],[-6.54,2.79],[-6.75,2.14]],.10,red);f2.position.z=-.05;fg.add(f2);
 add(jet,SP(.06,8),new THREE.MeshBasicMaterial({color:s>0?0x30ff80:0xff3020}),-2.6,.02,s*5.62,0);
 const z0=.12*s,z1=1.06*s;hexa([[-6.8,.40,z0],[-6.8,.40,z1],[-6.8,-.40,z1],[-6.8,-.40,z0],[-7.95,.14,z0],[-7.95,.14,z1],[-7.95,-.14,z1],[-7.95,-.14,z0]],nm);
 hexa([[-7.94,.09,z0*1.6],[-7.94,.09,z1*.94],[-7.94,-.09,z1*.94],[-7.94,-.09,z0*1.6],[-7.98,.09,z0*1.6],[-7.98,.09,z1*.94],[-7.98,-.09,z1*.94],[-7.98,-.09,z0*1.6]],new THREE.MeshBasicMaterial({color:0xffa020,side:THREE.DoubleSide}));
}
// engine internals
const eng=G(jet);eng.position.z=.58;eng.scale.set(1,.86,.86);const rot=G(eng);for(let i=0;i<9;i++){const X=-4.15-i*.26,rr=.46-(i%3)*.04;const d=G(rot);d.position.x=X;add(d,CY(.14,.14,.1,14),metal).rotation.z=PI/2;for(let j=0;j<18;j++){const a=j/18*2*PI;const b=add(d,BX(.02,rr-.1,.09),metal,0,cos(a)*(rr/2+.08),sin(a)*(rr/2+.08));b.rotation.x=a;b.rotation.y=.5}}add(eng,CY(.07,.07,2.5,12),dark,-5.2,0,0).rotation.z=PI/2;
// cockpit
const ck=G(jet);add(ck,BX(2.4,.05,.95),blk,3.65,-.52,0);add(ck,BX(.12,.8,1.0),dark,4.82,-.1,0);add(ck,BX(.5,.3,.9),dark,4.7,.32,0);add(ck,BX(.08,1.25,.7),dark,2.52,.02,0);
const dsp=cv(256,160,(x,w,h)=>{x.fillStyle='#04100a';x.fillRect(0,0,w,h);x.strokeStyle='#3dff9a';x.fillStyle='#3dff9a';x.lineWidth=3;for(let i=0;i<5;i++){x.beginPath();x.moveTo(20,20+i*28);x.lineTo(60+i*34%150,20+i*28);x.stroke()}x.strokeRect(150,20,86,86);x.fillStyle='#ff3b22';x.fillRect(150,122,86,22)});
const dm=new THREE.MeshBasicMaterial({map:dsp,color:0xffffff});for(const z of[-.24,.24]){const p=add(ck,new THREE.PlaneGeometry(.34,.24),dm,4.74,.02,z,0);p.rotation.y=-PI/2}add(ck,BX(1.6,.16,.14),dark,3.7,-.3,-.46);const warn=add(ck,BX(.06,.06,.5),new THREE.MeshBasicMaterial({color:0xff2a10}),4.42,.42,0,0);
for(const z of[-.16,.16]){const r=add(ck,BX(.05,1.5,.05),metal,2.82,.1,z);r.rotation.z=.12}
// canopy
const can=G(S);const cg=(()=>{const P=[],I=[],N=26,n=20;for(let i=0;i<=N;i++){const u=i/N,x=2.9*(u-.5);const hh=.86*pow(sin(PI*cl(.02+u*.97)),.62)*(u>.5?1-.25*(u-.5):1),w=.47*pow(sin(PI*cl(.05+u*.9)),.4);for(let j=0;j<=n;j++){const a=PI*j/n;P.push(x,sin(a)*hh,cos(a)*w)}}for(let i=0;i<N;i++)for(let j=0;j<n;j++){const a=i*(n+1)+j,b=a+n+1;I.push(a,a+1,b,b,a+1,b+1)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g})();
const glass=new THREE.MeshPhysicalMaterial({color:0xffc860,roughness:.04,metalness:0,transparent:true,opacity:.16,side:THREE.DoubleSide,envMapIntensity:2.2,clearcoat:1,depthWrite:false});add(can,cg,glass,0,0,0,0).renderOrder=3;add(can,cg,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,vertexShader:`varying vec3 n,v;void main(){vec4 p=modelViewMatrix*vec4(position*1.004,1.);n=normalize(normalMatrix*normal);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}`,fragmentShader:`varying vec3 n,v;void main(){float f=1.-abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(vec3(1.,.86,.42),f>.80?1.:f>.62?.38:.10);}`}),0,0,0,0).renderOrder=4;
{const pts=[];for(let i=0;i<=40;i++){const a=i/40*2*PI;pts.push(V(cos(a)*1.44,0,sin(a)*.47))}add(can,new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts,true),60,.035,6,true),M(0x3a4047,.5,.5));}
// seat
const seat=G(S);{add(seat,BX(.52,.12,.46),dark,.02,-.06,0);add(seat,BX(.46,.06,.40),vest,.04,.02,0);const b=add(seat,BX(.12,1.0,.42),dark,-.30,.46,0);b.rotation.z=.10;add(seat,BX(.18,.26,.36),M(0xe0281f,.7,0),-.37,.97,0);add(seat,BX(.07,.20,.26),vest,-.25,.93,0);
 for(const z of[-.25,.25]){add(seat,BX(.5,.22,.03),dark,.0,.04,z);add(seat,BX(.08,1.1,.03),metal,-.34,.5,z).rotation.z=.10;add(seat,CY(.035,.035,.9,10),metal,-.42,.45,z*.6).rotation.z=.10}
 add(seat,BX(.42,.14,.34),metal,-.04,-.19,0);for(let i=0;i<4;i++)add(seat,CY(.035,.055,.09,12),blk,-.16+(i%2)*.22,-.29,i<2?-.1:.1);
 const st=cv(64,64,(x)=>{x.fillStyle='#d9a50f';x.fillRect(0,0,64,64);x.fillStyle='#15130c';for(let i=-2;i<6;i++){x.beginPath();x.moveTo(i*20,0);x.lineTo(i*20+10,0);x.lineTo(i*20+40,64);x.lineTo(i*20+30,64);x.fill()}});st.wrapS=st.wrapT=1000;st.repeat.set(6,1);
 seat.userData.h=add(seat,new THREE.TorusGeometry(.10,.020,8,22),new THREE.MeshStandardMaterial({map:st,roughness:.5,emissive:0x6b4a00,emissiveIntensity:.35}),.24,.12,0)}
const handle=seat.userData.h;handle.rotation.y=PI/2;handle.scale.set(1,1.1,1);
// pilot
const pil=G(S),seg=[];const bone=(a,b,r1,r2,m)=>{const c=add(pil,CY(r2,r1,1,12),m),s=add(pil,SP(r1,12),m),e=add(pil,SP(r2,12),m);seg.push([a,b,c,s,e])};
for(const s of['L','R']){bone('hip'+s,'kn'+s,.092,.070,suit);bone('kn'+s,'an'+s,.066,.048,suit);bone('an'+s,'to'+s,.052,.045,boot);bone('sh'+s,'el'+s,.062,.050,suit);bone('el'+s,'ha'+s,.048,.038,suit);}
const gl_=['L','R'].map(()=>add(pil,SP(.05,12),glove));
const tor=G(pil);add(tor,new THREE.CapsuleGeometry(.155,.34,6,16),suit,0,.27,0).scale.set(.86,1,1.12);add(tor,BX(.27,.34,.37),vest,.015,.36,0);for(const z of[.1,-.1]){add(tor,BX(.30,.5,.045),strap,.01,.30,z);add(tor,BX(.06,.1,.09),vest,.165,.28,z*1.05);add(tor,BX(.02,.05,.06),metal,.17,.42,z)}add(tor,BX(.31,.05,.39),strap,0,.10,0);
const hd=G(tor);hd.position.set(.02,.68,0);add(hd,CY(.06,.07,.12,12),suit,0,-.12,0);const hs=add(hd,SP(.150,26),helm,-.01,.06,0);hs.scale.set(1.08,1,.95);const vs=add(hd,new THREE.SphereGeometry(.153,24,14,PI-.95,1.9,1.12,.62),visor,.0,.062,0);vs.scale.set(1.09,1.03,.97);vs.rotation.y=0;const mk=add(hd,new THREE.CapsuleGeometry(.047,.05,6,12),rubber,.135,-.045,0);mk.rotation.z=1.2;add(hd,BX(.02,.03,.28),strap,-.02,.02,0);{const b=add(hd,new THREE.SphereGeometry(.156,24,16,0,2*PI,0,PI),M(0xe0281f,.5,0),-.01,.06,0);b.scale.set(1.08,1.01,.24)}
const hose=add(tor,new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(.17,.60,0),V(.26,.5,.04),V(.2,.38,.1),V(.12,.3,.15)]),16,.018,8),rubber);
const POSE={
 sit:{hipL:[-.12,.12,.1],knL:[.36,.22,.14],anL:[.52,-.24,.14],toL:[.68,-.27,.15],shL:[-.13,.60,.2],elL:[.04,.36,.27],haL:[.32,.30,.22]},
 pull:{hipL:[-.12,.12,.1],knL:[.34,.23,.13],anL:[.44,-.24,.12],toL:[.60,-.27,.12],shL:[-.13,.59,.19],elL:[.03,.33,.25],haL:[.24,.21,.045]},
 fly:{hipL:[-.12,.12,.1],knL:[.34,.26,.17],anL:[.42,-.2,.2],toL:[.57,-.24,.22],shL:[-.13,.59,.19],elL:[.02,.34,.27],haL:[.22,.23,.05]},
 hang:{hipL:[-.1,.10,.1],knL:[-.02,-.36,.13],anL:[-.10,-.80,.12],toL:[.06,-.88,.13],shL:[-.11,.60,.2],elL:[.0,.80,.30],haL:[-.05,1.04,.22]}};
// parachute
const chuteG=(n,flat)=>{const P=[],Cc=[],I=[],gr=n,m=8;return(open,Rm,cols)=>{const pos=[],col=[];for(let i=0;i<gr;i++){const c=new THREE.Color(cols[i%cols.length]);for(let j=0;j<m;j++)for(const[di,dj]of[[0,0],[1,0],[0,1],[1,0],[1,1],[0,1]]){const a=(i+di)/gr*2*PI,v=(j+dj)/m;const th=v*PI*.52*lerp(.55,1,open);let rr=sin(th)*Rm*lerp(.16,1,open);const sc=1+(.10)*(di==0||di==1?0:0);const y=cos(th)*Rm*lerp(1.25,.82,open);pos.push(cos(a)*rr*sc,y,sin(a)*rr*sc);const k=.85+.15*((i+di)%1);col.push(c.r*k,c.g*k,c.b*k)}}return[pos,col]}};
const mkChute=(n,cols)=>{const g=G(S),geo=new THREE.BufferGeometry(),N=n*8*6;geo.setAttribute('position',new THREE.BufferAttribute(new Float32Array(N*3),3));geo.setAttribute('color',new THREE.BufferAttribute(new Float32Array(N*3),3));const me=add(g,geo,new THREE.MeshStandardMaterial({vertexColors:true,side:THREE.DoubleSide,roughness:.9,flatShading:false,emissive:0x2a1a10,emissiveIntensity:.5}));me.frustumCulled=false;const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*6),3));const ls=new THREE.LineSegments(lg,new THREE.LineBasicMaterial({color:0x0d0b20}));ls.frustumCulled=false;ls.layers.set(1);g.add(ls);const f=chuteG(n);
 return{g,set(open,Rm,L){const[p,c]=f(open,Rm,cols);geo.attributes.position.array.set(p);for(let i=1;i<p.length;i+=3)geo.attributes.position.array[i]+=L;geo.attributes.color.array.set(c);geo.attributes.position.needsUpdate=geo.attributes.color.needsUpdate=true;geo.computeVertexNormals();const a=lg.attributes.position.array;const th=PI*.52*lerp(.55,1,open),rr=sin(th)*Rm*lerp(.16,1,open),y=cos(th)*Rm*lerp(1.25,.82,open)+L;for(let i=0;i<n;i++){const q=i/n*2*PI;a.set([0,0,0,cos(q)*rr,y,sin(q)*rr],i*6)}lg.attributes.position.needsUpdate=true}}};
const main=mkChute(14,['#f02a1c','#fff2d0']),drog=mkChute(10,['#ffd21f','#ff6a10']);
// debris
const deb=[];{const r=rng(9);for(let i=0;i<46;i++){const s=.15+r()*.75,g=new THREE.TetrahedronGeometry(s,0);g.scale(1+r()*1.6,.25+r()*.5,1);const m=add(S,g,r()<.6?M(0xaeb2dc,.6,0):dark);deb.push([m,r()*2*PI,r()*2-1,.3+r()*.9,r()*6,4+r()*12])}}
// ---------- fire and smoke sprites
const MX=520,pg=new THREE.InstancedBufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));pg.setIndex([0,1,2,0,2,3]);const A1=new THREE.InstancedBufferAttribute(new Float32Array(MX*4),4),A2=new THREE.InstancedBufferAttribute(new Float32Array(MX*4),4);pg.setAttribute('a1',A1);pg.setAttribute('a2',A2);
const pm=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uSun:{value:V()}},
 vertexShader:`attribute vec4 a1,a2;varying vec2 q;varying vec4 b;void main(){q=position.xy;b=a2;float c=cos(a2.y*6.3),s=sin(a2.y*6.3);vec4 m=viewMatrix*vec4(a1.xyz,1.);m.xy+=mat2(c,s,-s,c)*position.xy*a1.w;q=mat2(c,s,-s,c)*position.xy;gl_Position=projectionMatrix*m;}`,
 fragmentShader:`varying vec2 q;varying vec4 b;uniform vec3 uSun;${NOISE}
 void main(){float age=b.x,heat=b.z,op=b.w;vec2 p=q*1.5+b.y*37.;float n=fbm(p*1.6+vec2(0.,-age*1.5)),n2=fbm(p*3.4+n*2.);float d=length(q);float m=1.-d-(n-.5)*1.15-(n2-.5)*.35;float a=smoothstep(.02,.30,m);if(a<.01)discard;
  float T=clamp(heat*(.45+1.05*m+(n2-.5)*.9),0.,1.4);float sh=clamp(.5+dot(normalize(vec3(q,.6)),uSun)*.55+(n-.5)*1.2,0.,1.);
  vec3 smk=sh<.36?vec3(.035,.028,.12):sh<.62?vec3(.09,.07,.24):vec3(.22,.17,.40);if(b.w>1.5){smk=sh<.34?vec3(.30,.28,.58):sh<.6?vec3(.62,.62,.86):vec3(1.,.96,.92);op=b.w-2.;}else op=1.;
  vec3 c=T>.98?vec3(1.,1.,.90):T>.76?vec3(1.,.78,.13):T>.54?vec3(1.,.42,.04):T>.37?vec3(.86,.10,.04):T>.26?vec3(.36,.02,.07):smk;a=step(.10,m);
  float al=a*clamp(op,0.,1.)*(1.-smoothstep(.75,1.,age));gl_FragColor=vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  al=al>.5?1.:(al>.2?al:0.);gl_FragColor=vec4(gl_FragColor.rgb*al,al);}`});
const pts=new THREE.Mesh(pg,pm);pts.frustumCulled=false;pts.renderOrder=5;S.add(pts);
let Q=[];const puff=(x,y,z,s,age,seed,heat,k=1)=>{if(s>.01&&age<1)Q.push([x,y,z,s,age,seed,heat,k])};
const sd=(n,s)=>{const r=rng(s);return Array.from({length:n},()=>[r(),r(),r(),r(),r(),r()])};const B1=sd(46,1),B2=sd(120,2),TR=sd(80,3),RK=sd(34,4),SM=sd(60,6),WP=sd(16,8),EM=sd(90,12);
const blast=(sdv,c,e0,size,life,e,dr)=>{if(e<e0)return;for(const[a,b,r,l,dl,u]of sdv){const t=(e-e0-dl*life*.18)/(life*(.6+.6*l));if(t<=0||t>=1)continue;const an=a*2*PI,el=(b*2-1),v=size*pow(.12+r*.88,.7)*(1-pow(1-min(1,t*1.7),3)),ch=sqrt(1-el*el);puff(c.x+cos(an)*ch*v-dr*(e-e0),c.y+el*v*.9+t*size*.22,c.z+sin(an)*ch*v*.8,size*(.20+.24*u)*min(1,t*7+.12)*(1+t*.5),t*.96,u*9+a,cl(1.35-t*2.0,0,1.35))}};
// ---------- motion (same clock as the soundtrack)
const jetP=e=>{const u=max(0,e-.25);return[V(-8*u/28,-70*u*u/28,0),-(.06*sm(-1.1,.2,e)+.30*u*u),-.10*sm(-1.1,.3,e)-.9*u*u]};
const S0=V(3.22,-.34,0);const seatP=e=>{let x=0,y=0;if(e<=.13);else if(e<=.33){const v=(e-.13)/.2;x=-10*v*v;y=-62*v*v}else{const u=e-.33,w=min(u,.75);x=-10-120*w-620*w*w-(u-w)*260;y=-62-620*u+330*w*w+max(0,u-w)*495}return V(S0.x+x/28,S0.y-y/28,0)};
const spin=e=>pow(cl((e-.72)/.8),1.15)*2*2*PI+(e>1.52?.4*sin((e-1.52)*16)*exp(-(e-1.52)*6):0);
const K=[ // t, follow, dx,dy,dz, dist, azimuth, elevation : a continuous path, so the camera never stops circling
[0,0,.2,.0,0,22,1.0,.24],[.4,0,-.3,.0,0,21,.90,.25],[1.1,0,.7,.2,0,16,.66,.25],[1.6,.4,.4,.3,0,12,.40,.22],[2.2,.6,0,.2,0,22,-.15,.12],[2.75,1,0,-1.0,0,9,-1.36,.52],[3.2,1,0,-.6,0,10,-1.5,.34],[3.6,1,0,1.2,0,14,-1.5,.02],[4.2,1,0,2.4,0,15,-1.55,-.12],[4.8,1,0,2.4,0,16,-1.6,-.14],
[6.4,0,-1.8,.3,0,21,-1.25,.20],[7.8,0,-3.6,.2,0,12.5,-.75,.26],[9.4,0,-2.6,.2,0,10.5,.05,.22],[10.6,.6,1.2,.4,0,9,.65,.28],[12.0,1,.15,.35,0,4.4,.95,.48],[13.8,1,.2,.22,0,2.4,.55,.62],[14.8,.8,.3,.5,0,5.6,.15,.40],[16.6,0,3.5,.6,0,7.4,-.5,.34],[18.4,0,3.5,.8,0,7.8,.35,.26],[20.2,0,3.2,1.6,0,10.5,1.0,.10],
[21.6,1,-.05,.0,0,4.6,.75,-.22],[23.4,1,-.05,.15,0,3.6,.25,-.16],[25.2,1,0,.5,0,4.6,-.35,.10],[27.0,1,0,.1,0,9.5,-.8,.16],[28.6,.55,-1.6,.2,0,18,-1.50,.20],[30.8,.62,-1.6,.3,0,18,-1.60,.17],[32.6,.85,-.4,.0,0,12.5,-1.0,.16],[34.2,1,0,-.4,0,7.5,-.85,.34],[35.4,1,0,-.9,0,7.5,-1.2,.50],[36.8,1,0,-1.1,0,8.5,-1.5,.54],[38.3,1,0,-.9,0,10.5,-1.3,.42],
[39.4,1,-1.5,.6,0,10.5,.25,.10],[40.9,1,-1.5,.6,0,9,-.6,.14],[42.4,1,-.3,.3,0,6.5,-1.2,.12],[44.4,1,-.5,.9,0,9,-.6,.0],[46.2,1,-.2,2.2,0,13.5,.3,-.30],[48.2,1,0,2.7,0,12.5,1.3,-.45],[50.2,1,0,2.7,0,15,2.5,-.12],[51.8,1,0,.3,0,6,3.7,.04],[53.2,1,0,.1,0,4.3,4.5,.05],[55.4,1,0,.1,0,4.1,5.3,.04],[57.0,1,0,.7,0,18,5.9,.22],[58.6,1,0,.9,0,25,6.8,.34],[59.99,1,0,.9,0,34,7.5,.40]];
const K2=[[60,.2,.3,.2,0,19,1.0,.24],[60.5,.6,0,.2,0,21,.7,.16],[61.15,1,0,-.6,0,9,-.6,.4],[61.6,1,0,-1.0,0,9.5,-1.36,.52],[62.3,1,0,1.2,0,14,-1.4,.02],[63,1,0,2.4,0,15,-1.45,-.12],[64,1,0,2.4,0,17,-1.5,-.14]];
const cam=t=>{const k=t<60?K:K2;t=cl(t,k[0][0],k.at(-1)[0]);let i=0;while(i<k.length-2&&t>k[i+1][0])i++;const a=k[i],b=k[i+1],p=k[i-1]||a,q=k[i+2]||b,h=b[0]-a[0],u=(t-a[0])/h,u2=u*u,u3=u2*u;
 return a.slice(1).map((v,j)=>{j++;const s=(b[j]-v)/h,sl=p===a?s:(v-p[j])/(a[0]-p[0]),sr=q===b?s:(q[j]-b[j])/(q[0]-b[0]);const lim=(x,y)=>x*y<=0?0:2*x*y/(x+y);const m0=p===a?s:lim(sl,s),m1=q===b?s:lim(s,sr);return(2*u3-3*u2+1)*v+(u3-2*u2+u)*h*m0+(-2*u3+3*u2)*b[j]+(u3-u2)*h*m1})};
const up=V(0,1,0),qt=new THREE.Quaternion();
const RT=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthTexture:new THREE.DepthTexture(W,H,THREE.UnsignedIntType)});
const ps=new THREE.Scene(),pc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),pq=new THREE.ShaderMaterial({depthTest:true,depthFunc:THREE.AlwaysDepth,uniforms:{c:{value:RT.texture},d:{value:RT.depthTexture},nf:{value:new THREE.Vector2(.1,4000)}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`varying vec2 u;uniform sampler2D c,d;uniform vec2 nf;float L(vec2 p){float z=texture2D(d,p).x*2.-1.;return 2.*nf.x*nf.y/(nf.y+nf.x-z*(nf.y-nf.x));}
 void main(){vec2 e=vec2(1./${W}.,1./${H}.);float z=L(u),m=min(min(L(u+vec2(e.x,0.)),L(u-vec2(e.x,0.))),min(L(u+vec2(0.,e.y)),L(u-vec2(0.,e.y))));vec3 k=texture2D(c,u).rgb;float dd=texture2D(d,u).x;if(z-m>m*.018+.035){k=vec3(.004,.003,.012);}gl_FragColor=vec4(k,1.);gl_FragDepth=dd;
 #include <colorspace_fragment>
 }`});ps.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),pq));
for(const l of[key,fill,Lf,Lr,Lb])l.layers.enableAll();pts.layers.set(1);can.children[0].layers.set(1);can.children[1].layers.set(1);
window.draw=(t,e)=>{const[f,dx,dy,dz,ds,az,el]=cam(t),[J,pz,rl]=jetP(e),sp=seatP(e),alive=e<BOOM+.02,n=Math.round(t*30),rr=rng(n+77);Q=[];
 const tg=J.clone().lerp(sp,f).add(V(dx,dy,dz));let sh=.12*exp(-abs(e-BLOW)*7)*(e>BLOW)+.22*exp(-abs(e-BOOM)*5)*(e>BOOM)+(e>.12&&e<.36?.05:0)+(e>-1.1&&e<.12?.012:0);if(t>48&&t<60)sh=0;sh*=ds/12;
 tg.x+=(rr()-.5)*sh*2;tg.y+=(rr()-.5)*sh*2;C.position.set(tg.x+sin(az)*cos(el)*ds,tg.y+sin(el)*ds,tg.z+cos(az)*cos(el)*ds);C.up.set((rr()-.5)*sh*.1,1,0);C.lookAt(tg);C.updateMatrixWorld();
 const vo=sm(51.6,52.6,t)*(1-sm(55.5,56.2,t));if(vo>0)C.setViewOffset(W,H,W*.19*vo,0,W,H);else C.clearViewOffset();const E=C.matrixWorld.elements;sky.uniforms.uR.value.set(E[0],E[1],E[2]);sky.uniforms.uU.value.set(E[4],E[5],E[6]);sky.uniforms.uF.value.set(-E[8],-E[9],-E[10]);sky.uniforms.uT.value=Math.tan(C.fov*PI/360);sky.uniforms.uOff.value.set(e*.9+C.position.x*.004,0);sky.uniforms.uAlt.value=30+C.position.y*.2;
 key.position.copy(tg).add(V(-7,20,22));key.target.position.copy(tg);const fs=ds>20?1.5:ds>8?1:.35;Object.assign(key.shadow.camera,{left:-9*fs,right:9*fs,top:9*fs,bottom:-9*fs});key.shadow.camera.updateProjectionMatrix();fill.position.copy(tg).add(V(22,6,-20));fill.target.position.copy(tg);fill.color.set(0xff8a5a);fill.intensity=2.0;
 cutU.value=(t>6.6&&t<35.2)?1:0;
 jet.visible=alive;jet.position.copy(J);jet.rotation.set(rl,0,pz,'ZXY');jet.updateMatrixWorld();const jp=(x,y,z=0)=>V(x,y,z).applyMatrix4(jet.matrixWorld);
 rot.rotation.x=e<BLOW?e*70:e*9;rot.children.forEach((c,i)=>{c.visible=!(e>BLOW&&(i==3||i==4))});warn.visible=e>BLOW&&Math.floor(t*5)%2==0;
 // canopy
 {const u=max(0,e-.03);can.visible=alive||u<1;const b=jp(3.72,.36,0);can.position.set(b.x-u*5.7-u*u*53,b.y+u*23-u*u*11,b.z+u*1.5);can.rotation.set(rl+u*1.2,0,pz+u*5.5,'ZXY');if(e>1.0)can.visible=false}
 // seat + pilot
 const sep=e>1.76,th=spin(e);const inJ=1-sm(.13,.33,e);let pos=sp.clone();if(e<.33){const q=jp(sp.x,sp.y,0);pos.lerp(q,inJ)}
 const lean=.06;if(!sep){seat.position.copy(pos);seat.rotation.set(rl*inJ+sin(th*.5)*.25*(e>.72&&e<1.6),0,pz*inJ+th+lean,'ZXY')}else{const u=e-1.76;seat.position.copy(sp).add(V(.7*u,-.7*u-15*u*u,-1.2*u));seat.rotation.set(u*1.5,0,lean-u*2.6)}seat.visible=e<3.2;
 handle.position.y=.12+.10*sm(-.14,-.01,e);
 const sw=sm(1.9,2.5,e),dr=sm(1.42,1.52,e)*(1-sm(1.72,1.84,e)),st=sm(1.77,2.0,e),mn=sm(2.0,2.45,e);let D=V(-cos(.25)*(1-sw),.25+.75*sw,0).normalize();const sway=.09*sin(e*2.6)*sw;D.applyAxisAngle(V(0,0,1),sway);
 pil.position.copy(sep?sp:pos);if(sep){qt.setFromUnitVectors(up,D.clone().lerp(up,.25).normalize());pil.quaternion.copy(qt);pil.rotateY(.5*sw)}else pil.rotation.copy(seat.rotation);
 const wp=sm(-.35,-.12,e),wh=sm(1.76,1.95,e),wf=sm(.33,.5,e)*(1-wh),g14=sm(.12,.16,e)*(1-sm(.3,.38,e)),P={};
 for(const k in POSE.sit){const a=POSE.sit[k],b=POSE.pull[k],c=POSE.fly[k],d=POSE.hang[k];let v=a.map((x,i)=>lerp(lerp(lerp(x,b[i],wp),c[i],wf),d[i],wh));const j=(s)=>{const z=v[2]*s,w=wf*.03*sin(e*70+s+k.length)+wh*.03*sin(e*4+s*1.3+(k[0]=='k'));return V(v[0]+w*(k[0]=='a'||k[0]=='t'||k[0]=='k'?1:.2),v[1]-g14*(v[1]>.3?.05:0),z)};P[k]=j(1);P[k.replace('L','R')]=j(-1)}
 for(const[a,b,c,s,q]of seg){const p=P[a],r=P[b],d=r.clone().sub(p),L=d.length();c.position.copy(p).addScaledVector(d,.5);c.scale.set(1,L,1);c.quaternion.setFromUnitVectors(up,d.normalize());s.position.copy(p);q.position.copy(r)}
 gl_[0].position.copy(P.haL);gl_[1].position.copy(P.haR);tor.position.set(-.11,.08,0);tor.scale.y=1-.07*g14;tor.rotation.z=lerp(.08,-.04,wh);hd.rotation.z=-.22*g14+.10*wf*sin(e*40)*.3+(wh*-.15);
 // parachutes
 drog.g.visible=dr>.02&&e<1.85;if(drog.g.visible){const b=V(-.4,1.0,0).applyEuler(seat.rotation).add(seat.position);drog.g.position.copy(b);drog.g.quaternion.setFromUnitVectors(up,V(-.97,.2,.05).normalize());drog.set(sm(1.47,1.54,e),.75,3.0*dr)}
 main.g.visible=st>.02;if(main.g.visible){main.g.position.copy(P.shL.clone().lerp(P.shR,.5).add(V(0,.1,0)).applyQuaternion(pil.quaternion).add(pil.position));main.g.quaternion.setFromUnitVectors(up,D);main.set(mn,2.9,1.2+3.6*st)}
 // debris
 {const c=jetP(BOOM)[0],u=e-BOOM;for(const[m,a,b,v,r,w]of deb){m.visible=u>0&&u<2.4;if(!m.visible)continue;const k=v*21*(1-exp(-u*1.6))/1.6;m.position.set(c.x+cos(a)*k,c.y+b*k*.8-8*u*u,c.z+sin(a)*k*.8);m.rotation.set(r+u*w,r*2+u*w*.7,u*3);if(v>.8)for(let i=1;i<5;i++){const q=max(0,u-i*.035),k2=v*21*(1-exp(-q*1.6))/1.6;puff(c.x+cos(a)*k2,c.y+b*k2*.8-8*q*q,c.z+sin(a)*k2*.8,.28+.12*i,i*.17+u*.25,r+i,cl(.9-u*.7-i*.12))}}}
 // sprites
 blast(B1,jp(-5.2,.1,.2),BLOW,3.1,.62,e,5);blast(B2,alive?J.clone():jetP(BOOM)[0],BOOM,9.5,1.25,e,1.5);
 if(e>BLOW+.03)for(const[a,b,c,d,h,s]of TR){const u=fr(e*1.9+a);if((e-BLOW)*1.9<u)continue;if(!alive&&(e-BOOM)*1.9+.0>u)continue;const back=u*13;let p;if(alive)p=jp(-5.3,.15,.1);else p=jetP(BOOM)[0].clone().add(V(-5,0,0));puff(p.x-back+(b-.5)*.3,p.y+u*1.5+(c-.5)*(.5+u*2),p.z+(d-.5)*(.5+u*2),.35+1.15*u+.35*h,.05+u*.9,s*9,cl(1.15-u*2.4))}
 if(alive&&e>BLOW)for(let i=0;i<7;i++){const u=fr(i*.37+e*5),p=jp(-4.9-i%3*.35,.05+.5*u,.35);puff(p.x-u*.6,p.y,p.z,.28+.25*u,u*.8,i*1.7+Math.floor(e*5+i*.37),1.15-u*.7)}
 const dn=V(0,-1,0).applyEuler(seat.rotation),bk=V(-.04,-.3,0).applyEuler(seat.rotation).add(seat.position);
 if(e>.125&&e<.37)for(const[a,b,c,d,h,s]of RK){const u=fr(a+e*9);puff(bk.x+dn.x*u*1.5+(b-.5)*.5*(1+u),bk.y+dn.y*u*1.3,bk.z+(c-.5)*.5*(1+u),.14+.28*u,u*.8,s*7+Math.floor(a+e*9),1.3-u*.9)}
 if(e>.33&&e<.74)for(let i=0;i<30;i++){const u=fr(i/30+e*11),s=RK[i%34];puff(bk.x+dn.x*u*2.5+(s[1]-.5)*.14,bk.y+dn.y*u*2.5,bk.z+(s[2]-.5)*.14,.10+.20*u,u*.7,s[5]*7+i,1.4-u*.75)}
 for(let i=0;i<SM.length;i++){const eb=.34+i*.0067;if(eb>min(e,.74))break;const p=seatP(eb),ag=e-eb,s=SM[i];puff(p.x-ag*2.2+(s[0]-.5)*.2,p.y-1.1-ag*.3+(s[1]-.5)*.3,(s[2]-.5)*.5,.22+1.0*min(1,ag*1.6),cl(ag/1.5),s[5]*9,0,2+.75*(1-ag/1.5))}
 if(e>.028&&e<.2)for(let i=0;i<30;i++){const u=(e-.028)/.14,s=EM[i];if(u>=1)break;const x=2.4+i/30*2.7,z=i%2?.47:-.47,p=jp(x,.36,z);puff(p.x+(s[0]-.5)*u*.8,p.y+(s[1]-.1)*u*.6,p.z+(z>0?1:-1)*u*.5*s[2],(.07+.20*u)*(.6+s[3]),u*.95,s[5]*9,1.35-u*1.7)}
 for(const[a,b,c,d,h,s]of WP){const X=90-fr(a+e*.75)*180+sp.x*f;puff(X,tg.y+(b-.5)*26,tg.z-14-c*30,5+6*d,.2+.0*h,s*9,0,2+.16)}
 Q.sort((a,b)=>C.position.distanceToSquared(V(b[0],b[1],b[2]))-C.position.distanceToSquared(V(a[0],a[1],a[2])));Q=Q.slice(-MX);Q.forEach((q,i)=>{A1.setXYZW(i,q[0],q[1],q[2],q[3]);A2.setXYZW(i,q[4],fr(q[5]*.137)+.001,q[6],q[7])});A1.needsUpdate=A2.needsUpdate=true;pg.instanceCount=Q.length;pm.uniforms.uSun.value.copy(V(-7,20,10).normalize()).transformDirection(C.matrixWorldInverse);
 Lf.position.copy(jp(-5.2,.9,1.4));Lf.intensity=alive&&e>BLOW?(26+10*sin(e*47)+260*exp(-(e-BLOW)*6)):0;Lr.position.copy(bk).addScaledVector(dn,.6).add(V(0,0,.5));Lr.intensity=e>.125&&e<.75?26+6*sin(e*90):0;Lb.position.copy(jetP(BOOM)[0]);Lb.intensity=e>BOOM?420*exp(-(e-BOOM)*3.2):0;
 const flk=(e>BOOM?exp(-(e-BOOM)*26):0)*.8+(e>BLOW&&!(t>6.2&&t<8)?exp(-(e-BLOW)*14)*.5:0);sky.uniforms.uFl.value.set(flk,flk*.9,flk*.6);
 C.layers.set(0);R.setRenderTarget(RT);R.clear();R.render(S,C);R.setRenderTarget(null);R.clear();R.render(ps,pc);C.layers.set(1);R.render(S,C);C.layers.enableAll();
 const pr=v=>{const p=v.clone().project(C);return[(p.x+1)/2*W,(1-p.y)/2*H]};
 return{im:R.domElement.toDataURL('image/png'),p:{engine:pr(jp(-5.2,.3,.6)),handle:pr(V(.24,handle.position.y+.06,0).applyEuler(seat.rotation).add(seat.position)),canopy:pr(jp(3.7,1.2,0)),charge:pr(bk),bolts:pr(jp(4.9,.4,.45)),tail:pr(jp(-5.9,2.6,2.32)),rocket:pr(bk.clone().addScaledVector(dn,.4)),seat:pr(seat.position),drogue:pr(V(-.97,.2,.05).normalize().multiplyScalar(3.4).add(V(-.4,1.0,0).applyEuler(seat.rotation)).add(seat.position))}}};
window.ok=1;

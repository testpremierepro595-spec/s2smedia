import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const FPS=25,W=1080,H=1920,Q=new URLSearchParams(location.search),K_=+(Q.get('k')||1),RW=W*K_,RH=H*K_;
let hx,hy;const Y='#FF7A1A',MD='#072B2A';
const V=(x,y,z)=>new T.Vector3(x,y,z),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
const E={l:x=>x,o:x=>1-(1-x)**4,i:x=>x**4,io:x=>x<.5?8*x**4:1-(-2*x+2)**4/2,s:x=>x*x*(3-2*x),rise:x=>1-(1-x)**5,back:x=>x<=0?0:x>=1?1:1+2.35*(x-1)**3+1.35*(x-1)**2};
const pr=(t,a,d,e='o')=>E[e](cl((t-a)/d));
const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=Math.round(w);c.height=Math.round(h);f&&f(c.getContext('2d'),c.width,c.height);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t};


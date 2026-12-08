/** Original deterministic motion primitives. Frame positions are composition-global. */
export type Pose = {x:number;y:number;scale:number;rotate:number;tilt:number;opacity:number;blur:number};
export type Key = Partial<Pose> & {frame:number};
const initial:Pose={x:0,y:0,scale:1,rotate:0,tilt:0,opacity:1,blur:0};
export const clamp=(v:number)=>Math.max(0,Math.min(1,v));
export const smooth=(v:number)=>{const t=clamp(v);return t<.5?16*t*t*t*t*t:1-Math.pow(-2*t+2,5)/2;};
export const progress=(f:number,start:number,end:number)=>smooth((f-start)/Math.max(1,end-start));
export const lerp=(a:number,b:number,t:number)=>a+(b-a)*t;
export function poseAt(frame:number,keys:Key[]):Pose {
 if(!keys.length) return {...initial};
 let last={...initial},previous=-Infinity;
 const filled=keys.map(k=>{if(k.frame<=previous)throw new Error('Pose keys must have increasing frames');previous=k.frame;last={...last,...k};return {...last,frame:k.frame};});
 if(frame<=filled[0].frame)return filled[0];
 for(let i=1;i<filled.length;i++)if(frame<=filled[i].frame){const a=filled[i-1],b=filled[i],t=progress(frame,a.frame,b.frame);const p={...initial};for(const key of Object.keys(initial) as (keyof Pose)[])p[key]=lerp(a[key],b[key],t);return p;}
 return filled[filled.length-1];
}
export function poseStyle(p:Pose){return {position:'absolute' as const,left:0,top:0,transformOrigin:'0 0',transform:`translate(${p.x}px,${p.y}px) perspective(1600px) rotateY(${p.tilt}deg) rotate(${p.rotate}deg) scale(${p.scale})`,opacity:p.opacity,filter:p.blur>0?`blur(${p.blur}px)`:'none'};}

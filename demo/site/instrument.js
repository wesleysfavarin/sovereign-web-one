/* Maré • síntese no navegador. A animação respeita prefers-reduced-motion. */
(()=>{
'use strict';
const $=s=>document.querySelector(s), canvas=$('canvas'),c=canvas.getContext('2d');
// Keep the DOM order aligned with the wrapped controls on phones.
const narrowControls=matchMedia('(max-width:700px),(max-aspect-ratio:4/5)');
function syncControls(){
 const pauseButton=$('#pause'), slider=$('.mix'), active=document.activeElement;
 if(narrowControls.matches) slider.before(pauseButton);
 else slider.after(pauseButton);
 if(active===pauseButton) pauseButton.focus({preventScroll:true});
}
syncControls();
narrowControls.addEventListener('change',syncControls);
const scenes=[
 ['Dunas',110,'#f2f3ee','#191912','#f74b20',[1,1.5,2.004,2.5,3.01]],
 ['Bruma',147,'#e6e8ef','#1b2030','#9077cc',[1,1.19,1.498,2.002,2.99]],
 ['Maré alta',196,'#deeee8','#092323','#0c968d',[.5,1,1.335,1.503,2.003]]
];
let index=0,t=0,pointer=0,target=0,power=.48,W,H,mobile,stop=()=>{},paused=false,reduced=false,last=0;
const {sin,cos,exp,PI}=Math;
function texture(){
 const el=document.createElement('canvas');el.width=el.height=160;
 const a=el.getContext('2d'),data=a.createImageData(160,160);
 let seed=234;
 for(let i=0;i<data.data.length;i+=4){seed=(1664525*seed+1013904223)>>>0;data.data[i]=data.data[i+1]=data.data[i+2]=seed>>>24;data.data[i+3]=255}
 a.putImageData(data,0,0);$('.dust').style.backgroundImage='url('+el.toDataURL()+')'
}
function resize(){
 W=canvas.offsetWidth;H=canvas.offsetHeight;mobile=matchMedia('(max-width:700px),(max-aspect-ratio:4/5)').matches;
 let d=Math.min(devicePixelRatio,mobile?1.18:1.6);canvas.width=W*d;canvas.height=H*d;c.setTransform(d,0,0,d,0,0);draw()
}
const hill=x=>exp(-x*x);
function draw(){
 c.clearRect(0,0,W,H);
 const phi=t*PI/6,glide=pointer*.016,flow=sin(phi)*.018+glide;
 const rows=mobile?49:103,cols=mobile?60:188,amp=(.65+power*.68)*(mobile?.61:1),origin=mobile?.655:.594;
 c.fillStyle=scenes[index][3];c.lineWidth=mobile?.72:.84;
 const horizon=origin*H;
 c.beginPath();c.moveTo(0,horizon);
 for(let i=0;i<=cols;i++){
  let x=i/cols;
  c.lineTo(x*W,H*Math.max((mobile?.58:.61)-.39*Math.max(0,x-.23),origin+amp*(.058*sin(6*x+.6)+.018*sin(17*x+flow*5)+.002*cos(155*x)+.002*sin(107*x)-.085*hill((x-.96+glide)/.142))))
 }
 c.lineTo(W,H);c.lineTo(0,H);c.fill();
 c.fillStyle=scenes[index][3];
 for(let j=0;j<rows;j++){
  let z=j/rows,base=origin+.055+.38*z*z;
  const alpha=(.19+.65*sin(PI*z)**.7)*Math.max(0,1-(z-.55)*2.9);
  c.strokeStyle='rgba(246,238,211,'+alpha+')';c.beginPath();
  for(let i=0;i<=cols;i++){
   let x=i/cols,u=x+.12*z+flow*cos(z*6);
   let a=sin(6.8*u+5*z+.18*sin(phi+z*8)),v=sin(14*u-6*z+.28*sin(phi+z*4));
   let y=index===0?
   .073*a+.029*v-.165*hill((u-.77+.12*sin(7*z))/.173)*hill((z-.19)/.29)-.088*hill((x-.18-.4*z)/.21)*hill((z-.49)/.26)+.028*sin(9*u+12*z):
   index===1?-.16*Math.abs(sin(u*10+z*4))**4*hill((z-.19)/.29)+.062*a+.025*sin(25*u+z*5)+.008*sin(95*u+z*3):
   .067*sin(10*u+4*z+sin(phi))+.056*sin(18*x+9*z+.6*cos(phi))+.035*cos(12*z-4*u)+.01*v;
   let h=H*Math.max(base+amp*y,(mobile?.572:.627)-.28*Math.max(0,Math.min(1,(x-.26)*2.6))+.011*sin(u*14+z*5));
   if(!i)c.moveTo(0,h);else c.lineTo(x*W,h);
  }
  c.lineTo(W,H+2);c.lineTo(0,H+2);c.fill();c.stroke();
 }
 const gr=c.createLinearGradient(0,H*(mobile?.675:.7),0,H*(mobile?.812:.9));gr.addColorStop(0,scenes[index][3]+'00');gr.addColorStop(1,scenes[index][3]);c.fillStyle=gr;c.fillRect(0,H*.66,W,H*.34)
}
function animate(){
 stop();const frozen=paused||reduced;
 if(!frozen)stop=frameLoop((dt,time)=>{t+=dt;pointer=damp(pointer,target,4,dt);if(time-last>1/28){draw();last=time}}, {target:canvas});
 document.body.classList.toggle('still',frozen);$('#pausetxt').textContent=frozen?'Ativar movimento':'Pausar movimento';signal(frozen?'reduced':'ready');draw()
}
let ctx,master,playing=false;const voices=[];
function mix(){
 if(!master)return;
 master.gain.setTargetAtTime(playing?power*.15:0,ctx.currentTime,.12);
 const a=scenes[index];voices.forEach((v,i)=>v.frequency.setTargetAtTime(a[1]*a[5][i],ctx.currentTime,.35))
}
function audio(){
 if(!ctx){
  ctx=new (window.AudioContext||window.webkitAudioContext)();master=ctx.createGain();master.gain.value=0;master.connect(ctx.destination);
  scenes[index][5].forEach((f,i)=>{
   const v=ctx.createOscillator(),g=ctx.createGain(),lfo=ctx.createOscillator(),depth=ctx.createGain();
   v.frequency.value=f*scenes[index][1];g.gain.value=.6/(i+1);lfo.frequency.value=.058+i*.017;depth.gain.value=.3/(i+1);
   lfo.connect(depth).connect(g.gain);v.connect(g).connect(master);lfo.start();v.start();voices.push(v)
  })
 }
 ctx.resume();playing=!playing;mix();$('#action').textContent=playing?'Pausar':'Ouvir';document.body.classList.toggle('playing',playing)
}
function scene(n){
 index=(n+3)%3;let [name,hz,paper,ink,sun]=scenes[index];
 document.body.classList.toggle('long',index===2);
 Object.entries({paper,ink,sun}).forEach(([k,v])=>document.documentElement.style.setProperty('--'+k,v));
 $('h1').textContent=name;$('#count').textContent='0'+(index+1)+' / 03';$('#tone').textContent=hz+' Hz';
 mix();draw()
}
for(let i=0;i<30;i++){let b=document.createElement('i');b.style.cssText='--bar:'+(4+Math.abs(sin(i*.9)*cos(i*.21))*31)+'px;--offset:-'+(i%7)/7+'s';$('.wave').append(b)}
$('#prev').onclick=()=>scene(index-1);$('#next').onclick=()=>scene(index+1);
$('#listen').onclick=audio;$('#about').onclick=()=>$('dialog').showModal();
$('#level').oninput=e=>{power=e.target.value/100;$('output').textContent=e.target.value+'%';e.target.style.setProperty('--value',e.target.value+'%');mix();draw()};
$('#pause').onclick=()=>{if(reduced){reduced=false;paused=false}else paused=!paused;animate()};
document.querySelectorAll('[data-index]').forEach(a=>a.onclick=()=>scene(+a.dataset.index));
addEventListener('keydown',e=>{if(e.target.matches('input')||$('dialog').open||e.ctrlKey||e.altKey||e.metaKey)return;if(e.key==='ArrowRight')scene(index+1);if(e.key==='ArrowLeft')scene(index-1)});
addEventListener('pointermove',e=>target=2*e.clientX/W-1,{passive:true});
addEventListener('resize',resize);
onScroll(()=>{$('.sun').style.transform='translate(-50%,-50%) translateY('+(paused||reduced?0:Math.min(scrollY,H)*.19)+'px)'});
texture();resize();onReducedMotion(v=>{reduced=v;animate()})
})();

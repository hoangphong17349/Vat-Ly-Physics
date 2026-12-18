
(function(){
"use strict";
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var TAU=Math.PI*2, rad=function(d){return d*Math.PI/180}, deg=function(r){return r*180/Math.PI};
var clamp=function(x,a,b){return Math.max(a,Math.min(b,x))};
var nf=function(x,d){return x.toFixed(d||0).replace('.',',')};
var MONO='12px "IBM Plex Mono", ui-monospace, Menlo, monospace';
var sims=[];

function colors(){
  var s=getComputedStyle(document.documentElement);
  var g=function(n){return s.getPropertyValue(n).trim()};
  return {fg:g('--fg'),mute:g('--mute'),line:g('--line'),lab:g('--lab'),acc:g('--accent'),acc2:g('--accent2'),acc3:g('--accent3')};
}
var C=colors();
function refreshColors(){C=colors();sims.forEach(function(s){s.dirty=true})}
matchMedia('(prefers-color-scheme: dark)').addEventListener('change',refreshColors);
new MutationObserver(refreshColors).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});

function arrow(ctx,x1,y1,x2,y2,hs){
  hs=hs||6;var a=Math.atan2(y2-y1,x2-x1);
  ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();
  ctx.beginPath();ctx.moveTo(x2,y2);
  ctx.lineTo(x2-hs*Math.cos(a-.45),y2-hs*Math.sin(a-.45));
  ctx.lineTo(x2-hs*Math.cos(a+.45),y2-hs*Math.sin(a+.45));
  ctx.closePath();ctx.fill();
}

function makeSim(id,opts){
  var root=document.getElementById(id);
  var canvas=root.querySelector('canvas');
  var ctx=canvas.getContext('2d');
  var s=Object.assign({root:root,canvas:canvas,ctx:ctx,w:0,h:0,dirty:true,visible:false,running:!reduce&&!!opts.animated,t:0,v:{}},opts);
  var pb=root.querySelector('[data-play]');
  s.setRun=function(b){s.running=b;if(pb)pb.textContent=b?'Tạm dừng':'Chạy';s.dirty=true};
  root.querySelectorAll('input[type=range],select').forEach(function(el){
    var out=root.querySelector('output[data-for="'+el.id+'"]');
    var upd=function(){
      var val=parseFloat(el.value);s.v[el.dataset.k]=val;
      if(out)out.textContent=(el.dataset.sign&&val>0?'+':'')+nf(val,+(el.dataset.dec||0))+(el.dataset.unit||'');
    };
    upd();
    el.addEventListener('input',function(){upd();s.dirty=true;if(s.onchange)s.onchange()});
  });
  function fit(){
    var r=canvas.getBoundingClientRect();var d=Math.min(window.devicePixelRatio||1,2);
    if(r.width<2)return;
    s.w=r.width;s.h=r.height;
    canvas.width=Math.round(r.width*d);canvas.height=Math.round(r.height*d);
    ctx.setTransform(d,0,0,d,0,0);s.dirty=true;
    if(s.onresize)s.onresize(s);
  }
  new ResizeObserver(fit).observe(canvas);fit();
  new IntersectionObserver(function(e){s.visible=e[0].isIntersecting;if(s.visible)s.dirty=true}).observe(canvas);
  if(pb){s.setRun(s.running);pb.addEventListener('click',function(){s.setRun(!s.running)})}
  root.querySelectorAll('[data-act]').forEach(function(b){
    b.addEventListener('click',function(){if(s.act)s.act(b.dataset.act);s.dirty=true});
  });
  sims.push(s);return s;
}

var last=performance.now();
function loop(now){
  var dt=Math.min(.05,(now-last)/1000);last=now;
  for(var i=0;i<sims.length;i++){
    var s=sims[i];
    if(!s.visible||!s.w)continue;
    if(s.running){s.t+=dt;if(s.step)s.step(dt)}
    if(s.running||s.dirty)render(s);
  }
  requestAnimationFrame(loop);
}
function render(s){
  s.dirty=false;var ctx=s.ctx,w=s.w,h=s.h;
  ctx.clearRect(0,0,w,h);ctx.fillStyle=C.lab;ctx.fillRect(0,0,w,h);
  ctx.save();s.draw(ctx,w,h,s.v,C,s);ctx.restore();
  if(s.info){var html=s.info(s.v,s);if(html!==s._html){s._html=html;s.root.querySelector('.read').innerHTML=html}}
}

window.Phys={makeSim:makeSim,arrow:arrow,nf:nf,rad:rad,deg:deg,clamp:clamp,TAU:TAU,MONO:MONO,reduce:reduce};
requestAnimationFrame(loop);
})();

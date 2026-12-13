/* 6つのタブ（2026-12-04）。#goose などのリンクで来たら、所属タブを開いてから移動する */
(function(){
'use strict';
var mts=Array.prototype.slice.call(document.querySelectorAll('.mt'));
var bar=document.getElementById('tabs');var top=document.querySelector('.top');
if(!mts.length||!bar)return;
function pad(){var h=top?top.offsetHeight:0;document.documentElement.style.setProperty('--hh',h+'px');document.documentElement.style.scrollPaddingTop=(h+bar.offsetHeight+12)+'px'}
pad();addEventListener('resize',pad);
function activate(pid,ev){
  var changed=false;
  mts.forEach(function(t){var on=t.getAttribute('aria-controls')===pid;if(on&&t.getAttribute('aria-selected')!=='true')changed=true;t.setAttribute('aria-selected',String(on));t.tabIndex=on?0:-1;var b=bar.querySelector('.mtabs-in');if(on&&b.scrollWidth>b.clientWidth){b.scrollLeft=t.offsetLeft-b.offsetLeft-(b.clientWidth-t.offsetWidth)/2}});
  document.querySelectorAll('.mpanel').forEach(function(p){p.classList.toggle('on',p.id===pid)});
  if(changed){dispatchEvent(new Event('resize'));if(window.gtag)gtag('event','tab_view',{tab:pid,how:ev||'click'})}
}
function panelOf(id){var el=document.getElementById(id);if(!el)return null;var p=el.classList.contains('mpanel')?el:el.closest('.mpanel');return p?{p:p,el:el}:null}
var anc=document.getElementById('tabs-anchor');
function toBar(){var y=anc.getBoundingClientRect().top+scrollY-(top?top.offsetHeight:0)-bar.offsetHeight;scrollTo({top:Math.max(0,y),behavior:'auto'})}  /* メニューが上にあるので、押したら中身の頭へ */
function route(hash,ev){
  if(!hash||hash.length<2)return false;var id;try{id=decodeURIComponent(hash.slice(1))}catch(e){return false}
  var r=panelOf(id);if(!r)return false;activate(r.p.id,ev);
  if(r.el===r.p){toBar()}else{r.el.scrollIntoView({block:'start'})}
  return true
}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;
  var h=a.getAttribute('href');var r=panelOf(decodeURIComponent(h.slice(1)));if(!r)return;
  e.preventDefault();history.pushState(null,'',h);route(h,a.classList.contains('mt')?'tab':'link');
  if(a.dataset.subtab){var st=document.getElementById(a.dataset.subtab);if(st)st.click();var r2=panelOf(decodeURIComponent(h.slice(1)));if(r2)r2.el.scrollIntoView({block:'start'})}  /* お繋ぎ文の中のタブまで開く（キリモリ） */
});
mts.forEach(function(t,i){t.addEventListener('keydown',function(e){var j=i;
  if(e.key==='ArrowRight')j=(i+1)%mts.length;else if(e.key==='ArrowLeft')j=(i+mts.length-1)%mts.length;else return;
  e.preventDefault();mts[j].focus();mts[j].click()})});
addEventListener('popstate',function(){if(!route(location.hash,'back'))activate('refer','back')});
if(location.hash)setTimeout(function(){route(location.hash,'load')},0);
})();

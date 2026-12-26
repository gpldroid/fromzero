(() => {
"use strict";
const reduceMotion=window.matchMedia("(prefers-reduced-motion: reduce)");
document.querySelectorAll("[data-scroll]").forEach(button=>button.addEventListener("click",()=>window.scrollTo({top:button.dataset.scroll==="bottom"?document.documentElement.scrollHeight:0,behavior:reduceMotion.matches?"auto":"smooth"})));
const success=document.querySelector("[data-contact-success]");if(success&&new URLSearchParams(location.search).get("sent")==="1")success.hidden=false;
const ticker=document.querySelector("[data-updates-ticker]");try{if(ticker&&sessionStorage.getItem("fromzero-ticker-dismissed")==="1")ticker.hidden=true}catch(_){}
ticker?.querySelector("[data-dismiss-ticker]")?.addEventListener("click",()=>{ticker.hidden=true;try{sessionStorage.setItem("fromzero-ticker-dismissed","1")}catch(_){}});
document.querySelectorAll(".mobile-drawer").forEach(drawer=>{const summary=drawer.querySelector("summary");drawer.querySelectorAll("a").forEach(link=>link.addEventListener("click",()=>drawer.open=false));document.addEventListener("keydown",event=>{if(event.key==="Escape"&&drawer.open){drawer.open=false;summary?.focus()}});document.addEventListener("click",event=>{if(drawer.open&&!drawer.contains(event.target))drawer.open=false})});
})();
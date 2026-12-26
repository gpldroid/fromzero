(() => {
"use strict";
const root=document.documentElement,button=document.querySelector("[data-theme-toggle]"),icon=document.querySelector("[data-theme-icon]");
const apply=(value,save)=>{const theme=value==="light"?"light":"dark";root.dataset.theme=theme;root.style.colorScheme=theme;if(button)button.setAttribute("aria-label",theme==="dark"?"تفعيل النمط الفاتح":"تفعيل النمط الداكن");if(icon)icon.textContent=theme==="dark"?"☀":"☾";if(save){try{localStorage.setItem("fromzero-theme",theme)}catch(_){}}};
apply(root.dataset.theme||"dark",false);button?.addEventListener("click",()=>apply(root.dataset.theme==="dark"?"light":"dark",true));
})();
(()=>{"use strict";
const ID="G-H2M3L2S26V", KEY="duolab_analytics_consent_v1";
let choice=null, started=false;
try{choice=localStorage.getItem(KEY)}catch{}
const banner=document.getElementById("cookie-banner");
const open=document.getElementById("cookie-settings");
if(!banner||!open)return;
const accept=document.getElementById("cookie-accept");
const reject=document.getElementById("cookie-reject");
function start(){
 if(started||choice!=="accepted"||location.hostname!=="duolabdigital.com.br")return;
 started=true;
 window["ga-disable-"+ID]=false;
 window.dataLayer=window.dataLayer||[];
 window.gtag=function(){window.dataLayer.push(arguments)};
 gtag("consent","default",{analytics_storage:"granted",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
 gtag("js",new Date());
 gtag("config",ID,{allow_google_signals:false,allow_ad_personalization_signals:false,send_page_view:false,page_location:location.origin+location.pathname,page_referrer:document.referrer.split(/[?#]/)[0]});
 gtag("event","page_view",{page_location:location.origin+location.pathname,page_referrer:document.referrer.split(/[?#]/)[0]});
 const script=document.createElement("script");script.async=true;script.src="https://www.googletagmanager.com/gtag/js?id="+ID;document.head.append(script);
}
function clearCookies(){for(const part of document.cookie.split(";")){const name=part.split("=")[0].trim();if(name==="_ga"||name.startsWith("_ga_")){for(const domain of ["","; domain="+location.hostname,"; domain=.duolabdigital.com.br"]){document.cookie=name+"=; Max-Age=0; path=/"+domain;}}}}
function choose(value){choice=value;try{localStorage.setItem(KEY,value)}catch{}banner.hidden=true;
 if(value==="accepted"){if(started){window["ga-disable-"+ID]=false;gtag("consent","update",{analytics_storage:"granted"});}else start();}
 else{window["ga-disable-"+ID]=true;if(started)gtag("consent","update",{analytics_storage:"denied"});clearCookies();}}
window.duolabTrack=(event,params={})=>{if(choice==="accepted"&&started)gtag("event",event,params)};
open.addEventListener("click",()=>{banner.hidden=false;accept.focus()});
accept.addEventListener("click",()=>choose("accepted"));reject.addEventListener("click",()=>choose("rejected"));
if(choice==="accepted")start();else if(choice!=="rejected")banner.hidden=false;
document.addEventListener("click",e=>{const a=e.target.closest("a");if(!a)return;const href=a.getAttribute("href")||"";const card=a.closest(".project");const name=card?.querySelector("h3")?.textContent||document.querySelector("[data-product]")?.dataset.product;const product=["Quando","Onde","Jadeu"].includes(name)?name:"unknown";if(a.hasAttribute("data-wa"))duolabTrack("whatsapp_click",{placement:a.classList.contains("floating-wa")?"floating":"contact"});else if(href==="mailto:contato@duolabdigital.com.br")duolabTrack("email_click");else if(href==="mailto:suporte@duolabdigital.com.br")duolabTrack("support_click");else if(href.startsWith("https://apps.apple.com/"))duolabTrack("app_store_click",{product});else if(href.startsWith("https://play.google.com/"))duolabTrack("google_play_click",{product});});
if("IntersectionObserver" in window){const observer=new IntersectionObserver(entries=>{for(const entry of entries){if(entry.isIntersecting&&choice==="accepted"&&started){duolabTrack(entry.target.id==="apps"?"portfolio_view":"service_view");observer.unobserve(entry.target)}}},{threshold:0.15});for(const section of ["apps","servicos"]){const el=document.getElementById(section);if(el)observer.observe(el)}}
})();
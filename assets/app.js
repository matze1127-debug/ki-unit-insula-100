"use strict";
const $=q=>document.querySelector(q);
const grid=$("#apps"),search=$("#search"),category=$("#category"),status=$("#status"),resultCount=$("#resultCount");
const base=window.location.href.split("#")[0].split("?")[0];
const repoUrl=base.endsWith("/")?base:base.slice(0,base.lastIndexOf("/")+1);
$("#repoUrl").textContent=repoUrl;
$("#copyRepo").addEventListener("click",async()=>{
  const btn=$("#copyRepo");
  try {await navigator.clipboard.writeText(repoUrl);btn.textContent="Kopiert";} catch(e){btn.textContent="Bitte URL markieren";}
  setTimeout(()=>btn.textContent="URL kopieren",1800);
});
const el=(tag,cls,content)=>{const a=document.createElement(tag);if(cls)a.className=cls;if(content!==undefined)a.textContent=content;return a;};
const link=(text,href)=>{const a=el("a","",text);a.href=href;return a;};
let apps=[];
function card(a){
  const root=el("article","app-card"), top=el("div","app-top");
  const image=document.createElement("img");image.loading="lazy";image.alt="";
  if(a.icon)image.src=a.icon;else image.src="assets/default-app.svg";
  image.onerror=()=>{image.onerror=null;image.src="assets/default-app.svg";};
  const names=el("div");names.append(el("small","",`Nr. ${a.number} · ${a.category}`),el("h3","",a.name));
  top.append(image,names);root.append(top);
  root.append(el("p","",a.description));
  const tags=el("div","tags");
  const bad=a.status==="image-build-required";
  tags.append(el("span",bad?"badge warn":"badge",bad?"Image-Build fehlt":"Vorlage · nicht live getestet"));
  if(a.licenseAttention)tags.append(el("span","badge warn","Lizenz prüfen"));
  root.append(tags);
  const links=el("div","links");links.append(link("Manifest ↗",a.manifest));
  if(a.readme)links.append(link("Hinweise ↗",a.readme));
  root.append(links);return root;
}
function render(){const q=search.value.toLocaleLowerCase("de").trim();const c=category.value;const s=status.value;
  const match=apps.filter(a=>(!q||(a.name+" "+a.description+" "+a.id).toLocaleLowerCase("de").includes(q))&&(!c||a.category===c)&&(!s||a.status===s));
  grid.replaceChildren(...match.map(card));resultCount.textContent=`${match.length} von ${apps.length} Anwendungen`;
}
fetch("apps.json",{cache:"no-store"}).then(r=>{if(!r.ok)throw Error("apps.json nicht abrufbar");return r.json();}).then(data=>{
  apps=data.apps;const options=[...new Set(apps.map(a=>a.category))].sort((a,b)=>a.localeCompare(b,"de"));
  for(const name of options){const o=el("option","",name);o.value=name;category.append(o);}
  render();search.addEventListener("input",render);category.addEventListener("change",render);status.addEventListener("change",render);
}).catch(e=>{resultCount.textContent="Katalogdaten konnten nicht geladen werden: "+e.message;});

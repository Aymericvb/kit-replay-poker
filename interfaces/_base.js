const $=i=>document.getElementById(i),S={h:'♥',d:'♦',c:'♣',s:'♠'},KC={h:'h',d:'d',c:'k',s:'s'},NS={h:'cœur',d:'carreau',c:'trèfle',s:'pique'},RG='23456789TJQKA';
const X=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),nf=(n,d=1)=>(+n).toLocaleString('fr-FR',{maximumFractionDigits:d});
const I=p=>`<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="${p}"/></svg>`;
const card=(c,m='')=>`<div class="c ${m} ${KC[c[1]]||''}" role="img" aria-label="${X(c[0]=='T'?'10':c[0])} de ${NS[c[1]]||''}">${c[0]=='T'?'10':X(c[0])}<em>${S[c[1]]||''}</em><s>${S[c[1]]||''}</s></div>`;
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

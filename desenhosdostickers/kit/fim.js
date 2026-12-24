
// ---- fim comum: legenda + flash. FLASH = lista de tempos; CC = cor da legenda por voz; CAPY(t) = altura da legenda
function cap(t){for(const[a,b,s,w]of D.caps)if(t>=a&&t<b){const k=.82+.18*bk(pr(t,a,a+.1));g.font=`900 112px ${MF}`;const f=Math.min(1,960/g.measureText(s).width);at(540,typeof CAPY==='function'?CAPY(t):1600,k*f,0,()=>tx(s,0,0,112,(typeof CC==='object'&&CC[w])||YL,'center',900,MF,34))}}
function render(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();draw(t);g.restore();g.globalAlpha=1;cap(t);for(const x of FLASH){const u=t-x;if(u>=0&&u<.12){g.globalAlpha=.55*(1-u/.12);g.fillStyle='#fff';g.fillRect(0,0,W,H);g.globalAlpha=1}}tx('@desenhosdostickers',540,72,30,'rgba(255,255,255,.85)','center',800,MF,7)}
window.shot=(t,q=.93)=>{render(t);return c.toDataURL('image/jpeg',q).slice(23)};render(0);

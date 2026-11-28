// Simulação de partidas completas no HTML (jsdom). Uso: npm i jsdom && node tests/simulacao.test.js [partidas por configuração]
const fs=require('fs'),path=require('path'),{JSDOM}=require('jsdom');
const file=path.join(__dirname,'..','Truco_Mineiro.html');
const N=+process.argv[2]||6,CONFIGS=[['dobrada','rodada'],['dobrada','mao'],['classica','rodada'],['classica','mao']];
const erros=[],stat={maos:0,partidas:0,trucos:0,corridas:0,empatadas:0,onze:0,ferro:0,cobertas:0,queimadas:0,passadas:0,rodadaTrucadaEmpate:0};
let cfgIdx=0,partidaNaConfig=0;
const dom=new JSDOM(fs.readFileSync(file,'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,beforeParse(w){w.__TRUCO_RAPIDO__=true;w.addEventListener('error',e=>erros.push('erro: '+e.message));w.addEventListener('unhandledrejection',e=>erros.push('promise: '+e.reason))}});
const w=dom.window,$=s=>w.document.querySelector(s),ev=c=>w.eval(c);
let ultimoScore=[0,0],ultimoHn=0,ultimoLog=0,ticks=0,parado=0,ultimaAssinatura='';
function checar(){const g=ev('G');if(!g||!g.hn)return;
 const esc=g.cfg.esc;
 if(g.score.some(x=>x<0||x>12))erros.push('placar fora de 0..12: '+g.score);
 if(g.score[0]<ultimoScore[0]||g.score[1]<ultimoScore[1])if(g.hn>=ultimoHn)erros.push('placar diminuiu '+ultimoScore+' → '+g.score);
 if(![...esc].includes(g.val))erros.push('valor da mão inválido: '+g.val);
 if(g.fer&&g.onze>=0)erros.push('Ferro e Onze ao mesmo tempo');
 const cartas=[...g.hands.flat(),...g.table.filter(Boolean).map(x=>x.c)];
 if(new Set(cartas.map(c=>c.r*4+c.s)).size!==cartas.length)erros.push('carta duplicada em jogo (mão '+g.hn+')');
 if(g.hands.some(h=>h.length>3))erros.push('jogador com mais de 3 cartas');
 if(g.table.filter(Boolean).length>4)erros.push('mais de 4 cartas na mesa');
 if(g.hands.some((h,i)=>h.length+(g.table[i]?1:0)>3))erros.push('cartas demais por jogador na rodada');
 if((g.fer||g.onze>=0)&&g.val!==(g.fer?esc[0]:esc[1]))erros.push('valor de mão especial incorreto: '+g.val);
 if(g.fer&&g.table.some(x=>x&&x.cv))erros.push('carta coberta na Mão de Ferro');
 if(g.round===0&&g.table.some(x=>x&&x.cv))erros.push('carta coberta na 1ª rodada');
 if(g.hn===ultimoHn||g.hn>ultimoHn)ultimoScore=g.score.slice();
 if(g.hn!==ultimoHn){ultimoHn=g.hn;stat.maos++;if(g.fer)stat.ferro++;else if(g.onze>=0)stat.onze++}
 while(ultimoLog<g.log.length){const t=g.log[ultimoLog++][1];
  if(/ pediu /.test(t))stat.trucos++;if(/ correu/.test(t))stat.corridas++;if(/Mão empatada/.test(t))stat.empatadas++;if(/coberta/.test(t))stat.cobertas++;if(/queimou/.test(t))stat.queimadas++;if(/passou as cartas/.test(t))stat.passadas++;
  if(/Placar \d+ × \d+/.test(t)&&/ganhou/.test(t)){const m=t.match(/ganhou (\d+) ponto/);if(m&&![...esc].includes(+m[1])&&+m[1]!==esc[0])erros.push('pontos inesperados: '+t)}}
}
function agir(){
 const setup=$('#setup');
 if(!setup.hidden){const [perfil,escopo]=CONFIGS[cfgIdx];$('#cfgp').value=perfil;$('#cfge').value=escopo;ultimoScore=[0,0];ultimoHn=0;ultimoLog=0;w.iniciar();return}
 const modal=$('#modal');
 if(!modal.hidden){const t=$('#mt').textContent,bt=[...$('#mbtn').children];
  let b;if(/venceu|Fim de jogo/.test(t)){stat.partidas++;partidaNaConfig++;if(partidaNaConfig>=N){partidaNaConfig=0;cfgIdx++}b=bt.find(x=>/Nova partida/.test(x.textContent))}
  else if(/Mão de/.test(t)&&/Jogar|Correr/.test(bt.map(x=>x.textContent).join()))b=Math.random()<.75?bt[0]:bt[bt.length-1];
  else b=bt[Math.floor(Math.random()*bt.length)];
  b.click();return}
 const g=ev('G');if(g&&g.wait){
  const r=Math.random();
  if(r<.12){w.trucoBtn();if(!ev('G.wait'))return}
  if(Math.random()<.3&&ev('G.round')>0&&!ev('G.fer'))w.coverBtn();
  const n=ev('G.hands[0].length');w.pick(Math.floor(Math.random()*n))}
}
const t0=Date.now();
const iv=w.setInterval(()=>{try{ticks++;checar();agir();
 const g=ev('G'),ass=g&&g.hn?JSON.stringify([g.hn,g.round,g.score,g.table.filter(Boolean).length,g.hands.map(h=>h.length),g.val,g.turn,!$('#modal').hidden]):'setup';
 if(ass===ultimaAssinatura)parado++;else{parado=0;ultimaAssinatura=ass}
 if(parado>4000)erros.push('jogo parado em '+ass);
 if(cfgIdx>=CONFIGS.length||erros.length>5||Date.now()-t0>170000){w.clearInterval(iv);fim()}}catch(e){erros.push('harness: '+e.stack)}},0);
function fim(){console.log(JSON.stringify(stat));console.log(erros.length?'FALHAS:\n'+[...new Set(erros)].slice(0,10).join('\n'):`OK: ${stat.partidas} partidas completas (${CONFIGS.length} configurações), ${stat.maos} mãos, sem violações de invariantes`);process.exit(erros.length?1:0)}

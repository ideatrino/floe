const DIRS=[[1,0],[1,-1],[0,-1],[-1,0],[-1,1],[0,1]];
let R=4,state={},toMove='B',phase='spread',redMaySwap=true,gameOver=false,winner=null;
let cells=[],NB={};
const K=(q,r)=>q+","+r, oppOf=p=>p==='B'?'R':'B';
function build(r){R=r;cells=[];NB={};for(let q=-R;q<=R;q++)for(let s=-R;s<=R;s++){const rr=-q-s;if(Math.abs(rr)<=R)cells.push([q,s]);}
 const set=new Set(cells.map(c=>K(c[0],c[1])));for(const[q,s]of cells)NB[K(q,s)]=DIRS.map(d=>[q+d[0],s+d[1]]).filter(n=>set.has(K(n[0],n[1])));}
function stonesOf(p){return cells.filter(c=>state[K(c[0],c[1])]===p);}
function empties(){return cells.filter(c=>state[K(c[0],c[1])]==='E');}
function legalSpreads(p){const st=stonesOf(p);if(!st.length)return empties();const o=new Set();
 for(const c of st)for(const n of NB[K(c[0],c[1])])if(state[K(n[0],n[1])]==='E')o.add(K(n[0],n[1]));return[...o].map(k=>k.split(',').map(Number));}
function newGame(r){build(r);state={};cells.forEach(c=>state[K(c[0],c[1])]='E');toMove='B';phase='spread';redMaySwap=true;gameOver=false;winner=null;}

// random self-play using same rules; test swap on turn 2 sometimes
function play(seed,doSwap){let rng=mulberry(seed);newGame(4);let plies=0,swapped=false;
 while(true){
   // start of turn win check
   if(legalSpreads(toMove).length===0){gameOver=true;winner=oppOf(toMove);return{plies,winner,swapped};}
   // swap option
   if(doSwap&&!swapped&&toMove==='R'&&redMaySwap&&stonesOf('R').length===0){
     for(const k in state)if(state[k]==='B')state[k]='R';redMaySwap=false;toMove='B';swapped=true;continue;}
   const ls=legalSpreads(toMove);const sp=ls[Math.floor(rng()*ls.length)];state[K(sp[0],sp[1])]=toMove;
   if(toMove==='R')redMaySwap=false;
   const e=empties();if(e.length&&rng()<0.7){const f=e[Math.floor(rng()*e.length)];state[K(f[0],f[1])]='F';}
   plies++;toMove=oppOf(toMove);
   if(plies>200){return{plies,winner:'OVERRUN',swapped};}
 }}
function mulberry(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;}}

let draws=0,overrun=0,bw=0,N=3000,swapTests=0,swapOK=0;
for(let i=0;i<N;i++){const r=play(i,false);if(r.winner===null)draws++;if(r.winner==='OVERRUN')overrun++;if(r.winner==='B')bw++;}
for(let i=0;i<500;i++){const r=play(i+99999,true);if(r.swapped){swapTests++;if(r.winner==='B'||r.winner==='R')swapOK++;}}
console.log("random games:",N,"| draws:",draws,"| infinite/overruns:",overrun,"| Blue win%:",(bw/N*100).toFixed(1));
console.log("swap-path games that swapped:",swapTests,"| all resolved cleanly:",swapOK===swapTests);
console.log("LOGIC OK:", draws===0&&overrun===0&&swapOK===swapTests);

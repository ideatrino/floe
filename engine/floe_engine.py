"""
FLOE — reference engine & verification suite.
Run:  python floe_engine.py
Reproduces every empirical claim in the README (deterministic seeds).
"""
import random, math

DIRS = [(1,0),(1,-1),(0,-1),(-1,0),(-1,1),(0,1)]

def make_board(R):
    return {(q,s) for q in range(-R,R+1) for s in range(-R,R+1) if abs(-q-s)<=R}

def neighbors(c, cells):
    q,s=c
    return [(q+dq,s+ds) for dq,ds in DIRS if (q+dq,s+ds) in cells]

def opp(p): return 'R' if p=='B' else 'B'

class Floe:
    """Rules engine. State per cell: 'E' empty water, 'B'/'R' stones, 'F' frost."""
    def __init__(self, R=4):
        self.R=R; self.cells=make_board(R)
        self.state={c:'E' for c in self.cells}
        self.to_move='B'
    def stones(self,p): return [c for c in self.cells if self.state[c]==p]
    def empties(self): return [c for c in self.cells if self.state[c]=='E']
    def legal_spreads(self,p):
        st=self.stones(p)
        if not st: return self.empties()
        adj=set()
        for c in st:
            for n in neighbors(c,self.cells):
                if self.state[n]=='E': adj.add(n)
        return list(adj)

def random_game(R=4, seed=None):
    rng=random.Random(seed); g=Floe(R); plies=0
    while True:
        p=g.to_move; ls=g.legal_spreads(p)
        if not ls: return opp(p), plies          # p cannot spread -> p loses
        g.state[rng.choice(ls)]=p
        emp=g.empties()
        if emp and rng.random()<0.7: g.state[rng.choice(emp)]='F'
        plies+=1; g.to_move=opp(p)

def heuristic_move(g,p,rng):
    ls=g.legal_spreads(p)
    if not ls: return None
    o=opp(p); best=None; bestscore=-1e9
    cand=ls if len(ls)<=24 else rng.sample(ls,24)
    for sp in cand:
        g.state[sp]=p
        of=g.legal_spreads(o)
        freeze_opts=[None]+(of if of else [])
        if len(freeze_opts)>14: freeze_opts=[None]+rng.sample(of,13)
        for fr in freeze_opts:
            if fr is not None and g.state[fr]!='E': continue
            if fr is not None: g.state[fr]='F'
            opp_front=len(g.legal_spreads(o)); my_front=len(g.legal_spreads(p))
            score=(1e6 if opp_front==0 else (my_front-1.6*opp_front))+rng.random()*0.01
            if score>bestscore: bestscore=score; best=(sp,fr)
            if fr is not None: g.state[fr]='E'
        g.state[sp]='E'
    return best

def heuristic_game(R=4, seed=None):
    rng=random.Random(seed); g=Floe(R); plies=0
    while True:
        p=g.to_move; mv=heuristic_move(g,p,rng)
        if mv is None: return opp(p), plies
        sp,fr=mv; g.state[sp]=p
        if fr is not None: g.state[fr]='F'
        plies+=1; g.to_move=opp(p)

def verify():
    print("="*58); print("FLOE — VERIFICATION SUITE"); print("="*58)
    for R,label,N in [(4,"side-5 (61 cells)",4000),(5,"side-6 (91 cells)",1500)]:
        draws=0; lengths=[]; bw=0
        for i in range(N):
            w,pl=random_game(R,seed=i); lengths.append(pl)
            if w is None: draws+=1
            elif w=='B': bw+=1
        print(f"\n[{label}]  {N} random games")
        print(f"  draws / stalls / loops      : {draws}   (must be 0)")
        print(f"  length (plies): min {min(lengths)}  avg {sum(lengths)/len(lengths):.1f}  max {max(lengths)}")
        print(f"  first-player win (random)   : {bw/N*100:.1f}%")
    N=300; bw=0; draws=0; hl=[]
    for i in range(N):
        w,pl=heuristic_game(4,seed=10000+i); hl.append(pl)
        if w is None: draws+=1
        elif w=='B': bw+=1
    print(f"\n[side-5]  {N} heuristic games (NO swap rule)")
    print(f"  draws                       : {draws}")
    print(f"  first-player win (strong)   : {bw/N*100:.1f}%   <- why the swap rule exists")
    print(f"  avg length                  : {sum(hl)/len(hl):.1f} plies")
    print("="*58)

if __name__=="__main__":
    verify()

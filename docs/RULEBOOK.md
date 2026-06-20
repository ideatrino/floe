# FLOE
### An original two-player abstract strategy game

*Two ice floes spread across freezing water. Each turn you grow your floe and freeze open water to box in your opponent. The first player who can no longer spread is locked in — and loses. No dice, no cards, no luck, no draws, ever.*

This game was designed from the ground up to remove the known failure modes of classic board games. The mathematical reasoning behind each rule is in the section **"Why the rules are what they are."**

---

## 1. Components

- **The board:** a hexagonal field of 61 hexagonal cells (a "hexhex" of side 5). A printable board is included in `assets/` (`board_coordinates.svg`). Larger sides (6 → 91 cells, 7 → 127) make deeper games.
- **Stones:** ~30 stones in **Blue**, ~30 in **Red** (player floes).
- **Frost markers:** ~25 neutral white/grey markers (frozen water).

Anything works: two colors of glass beads for floes, pennies or grey stones for frost.

---

## 2. Key terms

- **Cell:** one hexagon. Empty cells are *open water*.
- **Adjacent:** two cells sharing an edge. An interior cell has 6 neighbors; edge cells have 4; corner cells have 3.
- **Your floe:** all of your stones currently on the board. Stones do not need to form one connected blob, but every stone after your first must be placed touching your floe (see below), so in practice your floe grows as connected territory.
- **Frozen cell:** a cell with a frost marker. Permanently blocked for **both** players.

---

## 3. The goal

> **You lose the instant it is your turn and you cannot legally place a stone.**
> Equivalently: **the last player able to grow their floe wins.**

There is no other win condition, no points to count to decide the winner, and **no draw is possible** (proof in §7).

---

## 4. A turn, step by step

On your turn you do **A**, then optionally **B**:

**A — Spread (required).** Place one stone of your color on an open-water cell that is **adjacent to your floe.**
- *Exception, first stone only:* your very first stone may go on **any** open-water cell.
- If no open cell is adjacent to your floe, you cannot Spread — **you lose immediately.**

**B — Freeze (optional).** Place one frost marker on **any** open-water cell anywhere on the board. That cell is frozen forever.

Then your opponent takes their turn.

That's the whole game.

---

## 5. The opening — the Swap Rule (this makes it fair)

Going first is a small advantage in almost every placement game. FLOE removes it with the **swap rule**:

1. **Blue** takes the first full turn (first stone anywhere, optional freeze).
2. **Red**, instead of replying normally, may **swap**: take over Blue's stone and frost as their own, becoming the "first" side, and let the other player continue as Blue. Red may only swap on this one turn.
3. From then on, play alternates normally.

Because Red can steal a too-strong opening, Blue is pushed to make a *balanced* first move. This mathematically neutralizes first-player advantage without any luck (see §7).

---

## 6. End of game — worked example

Picture late in the game: your floe sits in the top-right, but every open-water cell touching it has been frozen by your opponent or blocked by their stones. On your turn you look for an open cell next to your floe — there are none. You cannot Spread. **You lose**, even if you have more stones on the board than your opponent. Survival of your *frontier*, not size, is what matters.

This is why **Freeze** is your weapon: you spend it sealing the open water around the enemy floe, while keeping your own escape routes open.

---

## 7. Why the rules are what they are (the math)

Each rule targets a specific way that classic games fail.

**No draws — ever (parity / "normal play").**
Turns strictly alternate, and the rule "if you can't move, you lose" is the *normal-play convention* from combinatorial game theory. At any moment exactly one player is "to move." Either they have a legal Spread (game continues) or they don't (they lose, opponent wins). There is no game state that ends with *nobody* losing. Compare: tic-tac-toe, checkers, and top-level chess all drown in draws; FLOE cannot produce one by construction.

**The game always ends, with no repetition (a monovariant).**
Every turn permanently converts at least one open-water cell into a non-open cell (your stone, at minimum). The number of open cells therefore strictly decreases every single turn and can never go back up. A strictly decreasing whole number that is bounded below by 0 must hit bottom in a finite number of steps. So the game lasts **at most 61 turns** on the standard board and can never loop forever — a problem that plagues movement games (and forces clumsy repetition rules onto chess and Go).

**Fairness — no first-player advantage (strategy-stealing + the swap rule).**
A "strategy-stealing" argument shows that in symmetric placement games the first player can never be at a *disadvantage* — so any imbalance favors whoever moves first. The swap rule converts that into perfect fairness: if Blue's opening is strong, Red simply takes it; so Blue's best play is an opening that's a coin-flip either way. The same device makes the game Hex provably fair; here it does the same job with no randomness.

**Resistance to being "solved" (state-space size).**
"Secure" in the strongest practical sense means *nobody, including a computer, can memorize a winning script.* Each of 61 cells can be open, Blue, Red, or frozen, giving a raw ceiling near 4^61 ≈ 5 × 10^36 configurations; the realistic game-tree is astronomically large and has never been studied, let alone solved. (For scale, checkers — fully solved — has about 5 × 10^20 positions.) Bumping the board to side 6 or 7 pushes this far higher. No finite game is *unsolvable in principle*, so I won't claim that; but FLOE is comfortably beyond what current methods can crack, which is the honest meaning of "secure."

**No degenerate "always-win" strategy (built-in tension).**
Every turn pits two urges against each other: spend your Freeze attacking the enemy's frontier, or hold back and protect your own room to grow. Over-attack and you strand your own floe; turtle up and you get surrounded. I can't *prove* no dominant strategy exists (that would require solving the game), but designing in two opposed incentives is exactly what prevents the one-trick openings that ruin simpler games like Connect Four.

**No runaway leader, stays tense to the end (binary endgame).**
Many games (Monopoly, Risk, Catan) snowball: an early lead compounds into an unwinnable gap, and trailing players check out. FLOE keeps **no running score** — the result is decided only at the moment someone gets sealed in. A trailing player can claw back simply by freezing the leader's frontier. The game is contested until the final few moves.

---

## 8. Strategy primer

- **Control the center.** Center cells have 6 neighbors; edge and corner cells have only 4 or 3. A floe anchored centrally has far more frontier and is much harder to seal.
- **Frost is for offense.** Don't waste early freezes; spend them to choke the open water feeding the enemy floe.
- **Don't trap yourself.** Watch your *own* liberties. A greedy push into a pocket can leave you with one escape route the opponent gladly freezes.
- **Count frontier, not stones.** You can be "ahead" in stones and still lose. Always ask: *whose floe runs out of room first?*
- **Race for shared regions.** When both floes head for the same open zone, getting there first lets you wall the other out.

---

## 9. Variants

- **Depth dial:** side-5 board (61) for learning; side-6 (91) or side-7 (127) for tournament depth and even greater "security."
- **No-Frost FLOE:** drop the Freeze action entirely for a gentler, purely territorial game. Still draw-free and terminating; just less cutthroat.
- **Double-Frost:** each turn you may freeze up to **two** cells. Sharper, faster, more aggressive; games end sooner.
- **Margin scoring (for match play):** the loser's leftover unused open cells count as the winner's margin of victory. Lets you keep a series score without ever creating an in-game draw.
- **3–4 players (caution):** seat players in a turn order; when you can't Spread you're out, last surviving floe wins. **Honest warning:** any 3+ player deterministic game can suffer "kingmaking" (an eliminated-soon player choosing who wins). This is a known, unavoidable feature of multiplayer abstract games, not a flaw I can fully engineer away. The **two-player game is the mathematically clean one** — that's where all the guarantees above hold.

---

## 10. Quick reference card

```
FLOE — turn:
  A. SPREAD (must): place 1 stone on open water next to your floe.
         (your 1st stone: anywhere)   can't spread? -> you LOSE
  B. FREEZE (may): place 1 frost marker on any open cell (blocked forever).

OPENING: Blue goes first. Red may SWAP on its first turn only.

WIN: be the last player able to spread. No draws. No luck.
```

---

*FLOE is an original design by Ideatrino. Abstract-game space is enormous and well-explored, so I won't claim no one has ever built something adjacent — but this specific rule set is my own, assembled to hit the failure modes above.*

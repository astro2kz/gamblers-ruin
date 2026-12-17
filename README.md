# Gambler's Ruin: how a tiny edge decides who wins

A Python simulation of a gambler who bets £1 on a coin flip every turn until they reach £100 or go broke. It measures the win rate for every starting amount from £5 to £95, for a fair coin and for a slightly biased coin (48% chance of winning each flip).

![Fair vs biased coin](win_rate_fair_vs_biased.png)

## Key results
- Fair coin: win rate matches the exact formula, start ÷ 100 (£50 → 53% simulated vs 50% exact).
- Biased coin (p = 0.48): starting at £50, the win rate drops to 1.4% (exact: 1.8%).
- A 2% disadvantage per flip turns a coin toss into almost certain ruin, which is why casinos win.

## How to run
Python 3.10+.
    pip install -r requirements.txt
    python game.py

## Settings you can change
- `target`: amount that counts as a win (default £100)
- `games`: games per starting amount (default 2,000)
- `p`: chance of winning each flip (0.5 fair, 0.48 biased)

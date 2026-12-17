import random
import matplotlib.pyplot as plt

target = 100
games = 2000          # games for each starting amount


def gamblers_ruin(money, p):
    # play one game: bet £1 each turn until £0 or £target
    # p = chance of winning each flip (0.5 = fair coin)
    turnruns = [money]
    while 0 < money < target:
        if random.random() < p:
            money = money + 1
        else:
            money = money - 1
        turnruns.append(money)
    return turnruns


def win_rate(start, p):
    # play lots of games from 'start' and return the fraction that reach £target
    wins = 0
    for i in range(games):
        game = gamblers_ruin(start, p)
        if game[-1] == target:
            wins = wins + 1
    return wins / games


random.seed(42)
starts = list(range(5, 100, 5))   # £5, £10, ... £95

fair_rates = []
unfair_rates = []
for start in starts:
    fair_rates.append(win_rate(start, 0.5))
    unfair_rates.append(win_rate(start, 0.48))
    print(start, fair_rates[-1], unfair_rates[-1])

# exact answer for a fair coin: start / target
exact = [start / target for start in starts]

# Graph 1: fair coin
plt.figure()
plt.plot(starts, exact, "--", color="grey", label="exact: start / 100")
plt.plot(starts, fair_rates, "o", label="simulated, fair coin")
plt.xlabel("Starting money (£)")
plt.ylabel("Win rate (chance of reaching £100)")
plt.title("Win rate vs starting money (fair coin)")
plt.legend()
plt.savefig("win_rate_fair.png")

# Graph 2: fair vs biased coin
plt.figure()
plt.plot(starts, exact, "--", color="grey", label="exact: start / 100")
plt.plot(starts, fair_rates, "o", label="fair coin (p = 0.5)")
plt.plot(starts, unfair_rates, "o", color="red", label="biased coin (p = 0.48)")
plt.xlabel("Starting money (£)")
plt.ylabel("Win rate (chance of reaching £100)")
plt.title("Fair vs slightly biased coin")
plt.legend()
plt.savefig("win_rate_fair_vs_biased.png")
plt.show()

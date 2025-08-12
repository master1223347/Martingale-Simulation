import random
import csv

def sim(bank, base, target, maxr, fname):
    bal = bank
    profit = 0
    bet = base
    round = 0
    sess = 0
    high = bal

    with open(fname, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['round', 'outcome', 'bal', 'bet', 'profit'])

        while round < maxr and bal >= bet:
            round += 1
            win = random.choice([True, False])

            if win:
                bal += bet
                profit += bet
                outcome = 'win'
                bet = base
            else:
                bal -= bet
                profit -= bet
                outcome = 'loss'
                bet *= 2
                if bet > bal:
                    bet = bal

            # Write the current round BEFORE resetting profit
            w.writerow([round, outcome, bal, bet, profit])

            # Reset profit and bet only if target reached (after writing)
            if profit >= target:
                profit = 0
                bet = base
                sess += 1

            if bal > high:
                high = bal

            if bal <= 0:
                print(f"bankrupt after {round} rounds")
                break

    print(f"ended after {round} rounds with bal ${bal}")
    print(f"sessions completed: {sess}")
    print(f"highest bal: ${high}")

sim(1000000, 1, 1, 10000, 'mart.csv')

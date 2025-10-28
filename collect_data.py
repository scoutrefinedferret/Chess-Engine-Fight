import os
import engines

stockfish = engines.stockfish.removeprefix("engines/")
lc0 = engines.lc0.removeprefix("engines/")
dragon = engines.dragon.removeprefix("engines/")

stockfishvdragon = [0, 0, 0]
stockfishvlc0 = [0, 0, 0]
lc0vdragon = [0, 0, 0]

files = os.listdir("games")

rel_freq = 0

def calculate_results(engine1: str, engine2: str):
    if engine1 in file and engine2 in file:
        if engine1 == "stockfish" and engine2 == "dragon":
            if result == "1-0":
                stockfishvdragon[0] += 1
            elif result == "0-1":
                stockfishvdragon[2] += 1
            else:
                stockfishvdragon[1] += 1

        elif engine1 == "stockfish" and engine2 == "lc0":
            if result == "1-0":
                stockfishvlc0[0] += 1
            elif result == "0-1":
                stockfishvlc0[2] += 1
            else:
                stockfishvlc0[1] += 1

        elif engine1 == "lc0" and engine2 == "dragon":
            if result == "1-0":
                lc0vdragon[0] += 1
            elif result == "0-1":
                lc0vdragon[2] += 1
            else:
                lc0vdragon[1] += 1

for file in files:
    result = file.split("_")[2]
    file = file
    calculate_results(stockfish, dragon)
    calculate_results(stockfish, lc0)
    calculate_results(lc0, dragon)

stockfishvdragon_games = 0
stockfishvlc0_games = 0
lc0vdragon_games = 0

for num in stockfishvdragon:
    stockfishvdragon_games += num
for num in stockfishvlc0:
    stockfishvlc0_games += num
for num in lc0vdragon:
    lc0vdragon_games += num

with open("results.txt", "w") as f:
    f.write("[Stockfish vs. Dragon]\n")
    f.write(f"Stockfish Win Rate: {stockfishvdragon[0] / stockfishvdragon_games}\n")
    f.write(f"Dragon Win Rate: {(stockfishvdragon_games - stockfishvdragon[1] - stockfishvdragon[0]) / stockfishvdragon_games}\n")
    f.write(f"Draw Rate: {stockfishvdragon[1] / stockfishvdragon_games}\n\n")

    f.write("[Stockfish vs. Lc0]\n")
    f.write(f"Stockfish Win Rate: {stockfishvlc0[0] / stockfishvlc0_games}\n")
    f.write(f"Lc0 Win Rate: {(stockfishvlc0_games - stockfishvlc0[1] - stockfishvlc0[0]) / stockfishvlc0_games}\n")
    f.write(f"Draw Rate: {stockfishvlc0[1] / stockfishvlc0_games}\n\n")

    f.write("[Lc0 vs. Dragon]\n")
    f.write(f"Lc0 Win Rate: {lc0vdragon[0] / lc0vdragon_games}\n")
    f.write(f"Dragon Win Rate: {(lc0vdragon_games - lc0vdragon[1] - lc0vdragon[0]) / lc0vdragon_games}\n")
    f.write(f"Draw Rate: {lc0vdragon[1] / lc0vdragon_games}\n\n")

print(stockfishvdragon)
print(stockfishvlc0)
print(lc0vdragon)
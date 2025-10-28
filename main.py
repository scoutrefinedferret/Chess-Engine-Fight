import chess
import chess.engine
import chess.pgn
import datetime
import engines

# How many games to play
games = 50

# Engines found in engines.py
engine1_name = engines.stockfish
engine2_name = engines.dragon

# Start the engines
engine1 = chess.engine.SimpleEngine.popen_uci(engine1_name) # White
engine2 = chess.engine.SimpleEngine.popen_uci(engine2_name) # Black

def create_pgn():
    counter = 2

    for move in range(counter - 2, len(moves) + (len(moves) // 2), counter + 1):
        counter += 1
        moves.insert(move, f"{counter - 2}. ")
    
    name1 = engine1_name.split("/")[1]
    name2 = engine2_name.split("/")[1]

    game_dir = "games/"
    file = f"{name1}_{name2}_{board.result()}_{game_num + 1}.pgn"

    if "/" in file:
        for char in file:
            file = file.replace("/", "")

    with open(game_dir + file, "w") as f:
        f.write(f"[Event \"{name1} vs. {name2}\"]\n")
        f.write(f"[Date \"{str(datetime.datetime.now()).split(" ")[0]}\"]\n")
        f.write(f"[Round \"{str(game_num + 1)}\"]\n")
        f.write(f"[White \"{name1}\"]\n")
        f.write(f"[Black \"{name2}\"]\n")
        f.write(f"[Result \"{board.result()}\"]\n\n")
        for item in moves:
            f.write(str(item))
        f.write(board.result())

# Repeat for each game
for game_num in range(games):

    # Create the board
    board = chess.Board()

    moves = []

    # While game is not won
    while not board.is_game_over():

        # Engine 1 picks a move
        if not board.is_game_over():
            result1 = engine1.play(board, chess.engine.Limit(time=0.01))
            moves.append(board.san(result1.move) + " ")
            board.push(result1.move)

        # Engine 1 picks a move
        if not board.is_game_over():
            result2 = engine2.play(board, chess.engine.Limit(time=0.01))
            moves.append(board.san(result2.move) + " ")
            board.push(result2.move)
            
    create_pgn()

engine1.quit()
engine2.quit()

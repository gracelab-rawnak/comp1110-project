# FourSight

Connect Four in the terminal, against a computer that plays to a plan.

**Team:** Zohair Rehan, Ahmed Aaqil, Rawnak — COMP 1110, Fall 2026

**Repository:** https://github.com/gracelab-rawnak/comp1110-project

**Interactive app:** https://ai.studio/apps/999567df-b6d2-4669-8992-dd02464a3c23

## Description

You are X and the computer is O. Type a column from 1 to 7 and your piece drops to the lowest empty row. The first player to get four in a row (across, down or diagonally) wins; a full board with no winner is a draw.

The computer does not play at random. It takes a winning move if it has one, blocks you if you are about to win, avoids moves that hand you a win, and otherwise picks the best-scoring move, preferring the centre. After a game you can save it to a text file and replay it later.

A game starting from the menu:

```text
1) New game   2) Replay a saved game   3) Quit
> 1
...
Your move (1-7): 4

. . . . . . .
. . . . . . .
. . . . . . .
. . . . . . .
. . . . . . .
. . . X . . .
1 2 3 4 5 6 7
The computer plays column 4.

. . . . . . .
. . . . . . .
. . . . . . .
. . . . . . .
. . . O . . .
. . . X . . .
1 2 3 4 5 6 7
Your move (1-7):
```

## The files

**`project.py`** holds the whole game.

- `main()` runs the menu and the game loop. It is the only function that uses `input()` and `print()`, so everything else can be tested directly.
- Board (Ahmed): `drop_piece` drops a piece and returns a new board; `legal_moves` lists the columns that aren't full; `check_winner` returns `"X"`, `"O"`, `"draw"` or `None`; the `Board` class holds one game's grid and move history.
- Computer opponent (Rawnak): `winning_move` and `count_winning_moves` find immediate wins; `allows_double_threat` and `safe_moves` filter out moves that lose; `score_window` and `evaluate_board` score a position; `choose_move` puts it all together; `opponent` swaps X and O.
- Input, display and files (Zohair): `parse_move` turns typed text into a column or `None`; `render_board` builds the printed board; `save_game`, `load_game` and `replay_game` store and rebuild games.

**`test_project.py`** has 16 tests (57 assertions) covering every function except `main`; `save_game` and `load_game` share one test. They check each winning direction, stacking and full columns, typed input such as `"abc"`, `"0"`, `"4.5"` and `" 4 "`, saving and reloading a game, missing files, the computer winning, blocking and avoiding a trap, and the score of each kind of line. File tests use pytest's `tmp_path`, so they leave nothing behind.

**`requirements.txt`** lists pytest, which is needed only for the tests. The game itself uses the standard library alone.

## Design decisions

**A list of lists for the board.** Six rows of seven strings match the grid on screen, so printing is a join per row and a cell is just `board[row][col]`.

**`drop_piece` returns a copy.** The computer tries every column before choosing. Because the original board is never changed, it can test a move and throw it away with no undo step.

**A fixed order for the computer: win, block, stay safe, score.** The first three are certain; scoring is an estimate, so it only decides among moves that already pass the safety checks. A double threat is treated as a loss, because two winning squares at once can't both be blocked.

**How a position is scored.** `evaluate_board` looks at every line of four cells on the board and adds up what `score_window` gives each one:

| Line of four contains | Points |
|---|---|
| 4 of the computer's pieces | +100 |
| 3 of the computer's pieces and 1 empty cell | +5 |
| 2 of the computer's pieces and 2 empty cells | +2 |
| 3 of the opponent's pieces and 1 empty cell | −4 |
| anything else | 0 |

Each piece in the middle column adds 3 more, because that column is part of more possible fours than any other. When two moves score the same, the one nearer the centre wins.

**Input kept out of the logic.** `parse_move` never prints or asks again; it returns a column or `None`, and `main` keeps asking until it gets a column. That is what lets pytest test it.

**Saves store only the moves.** One column number per line. Replaying them through `drop_piece` rebuilds the exact board, and the file stays readable by a person.

**What we changed along the way.** `parse_move` started with an off-by-one range check that we corrected. The second player was first written as a zero (`"0"`) and is now the letter `"O"`. `load_game` used to crash on a missing file and now returns `None`, and `replay_game` now stops on an impossible move instead of crashing. Early work-in-progress files were merged into `project.py` and deleted.

## How to run it

```bash
pip install -r requirements.txt
python3 project.py
```

## How to run the tests

```bash
pytest test_project.py
```

## Known limitations

- The computer looks only one exchange ahead: its own move, your reply, and whether that reply leaves you two ways to win. A trap set up further in advance can still beat it.
- The scoring weights (100, 5, 2, −4) were chosen by hand and never tested against other values, so they are reasonable but probably not the strongest set.
- There is no two-player mode; the human is always X and always moves first.
- A replay shows the final board and the result only, not each move in turn.

## Individual contributions

- **Ahmed Aaqil:** `drop_piece`, `legal_moves`, `check_winner`, `Board`
- **Zohair Rehan:** `parse_move`, `render_board`, `replay_game`, `save_game`, `load_game`
- **Rawnak:** `opponent`, `winning_move`, `count_winning_moves`, `allows_double_threat`, `safe_moves`, `score_window`, `evaluate_board`, `choose_move`, `main`

## Sources

- **Google Search and Google's AI in the Chrome browser:** used throughout planning and development. In planning, they helped us organise our ideas and structure the project. While writing the code, we used them to look up how to write particular lines and to understand programming concepts.
- **Code ownership:** the code was written by Zohair Rehan, Ahmed Aaqil and Rawnak. Once it was finished, we had Google's AI check it. It found errors that we, as beginner programmers, had missed, and suggested fixes. We reviewed those suggestions and applied the ones we accepted, so some corrections in the final code are based on AI suggestions.
- **Written text:** the longer pieces of writing in the project, such as this README and the comments and docstrings in the code, were polished and formatted with AI.

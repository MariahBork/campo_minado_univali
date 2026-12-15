# Minesweeper

Minesweeper in **Python**, played in the terminal. The boards come from text files, so a
new level is a new map file instead of a code change.

## The game

The board starts hidden, every cell shown as `#`. You pick a row and column; the cell opens
and tells you how many mines are in its eight neighbours. Opening a cell with no adjacent
mine opens its neighbours too, which is what gives the game its momentum. Step on a mine
and the round ends.

You win by opening **every safe cell** — the mines do not need to be marked.

## The map format

Each map file starts with the board size, followed by the grid where `1` is a mine and `0`
is safe:

```
5 5
1 0 0 0 0
0 0 0 1 0
0 0 0 0 0
0 0 1 0 1
0 0 0 0 0
```

Three maps ship with the project and one is drawn at random each game.

## How it works

| Function | Role |
|---|---|
| `criarArrayMapas(qnt)` | Builds the list of available map names |
| `mapaAleatorio(mapas)` | Picks one at random |
| `criarMapa(arquivo)` | Parses the size and the grid from the file |
| `mapaUsuario(tamanho)` | Creates the hidden board shown to the player |
| `revelarEspaco(...)` | Opens a cell, returns a mine or the neighbour count |
| `verificarEspaco(...)` | Counts mines in the eight adjacent cells |
| `verificarVitoria(...)` | Decides whether the game continues or was won |

## How to run

Needs Python 3 and NumPy:

```bash
pip install numpy
```

```bash
git clone https://github.com/MariahBork/campo_minado_univali.git
cd campo_minado_univali
python3 main.py
```

Rows and columns are numbered from 1, matching what is on screen.

## Two bugs that were fixed here

**The player could never lose.** After stepping on a mine, the code set the game to over —
and then immediately called `verificarVitoria()`, which returned `True` for "keep playing"
and overwrote that value. The effect was that hitting a mine printed the `X` and the game
carried on. The fix only checks for victory when the player did not just die.

**The mine count was guessed from the board size.** Victory required opening
`tamanho * tamanho - (tamanho - 1)` cells, assuming the number of mines grows with the
board. The maps do not follow that rule, so the win condition could trigger too early or
never. It now counts the actual mines in the map.

Both are the same class of bug: two pieces of state describing the same thing, and one
silently overwriting the other.

## Structure

```
campo_minado_univali/
├── main.py          game loop and input handling
├── functions.py     map loading, mine counting, win check
└── mapas/           map files
```

## What I would do differently

- **Recursive flood fill** for empty cells, instead of only opening the immediate
  neighbours — a zero region should open in full.
- **Flagging mines**, so the player can mark what they have deduced.
- **Validate the map file** on load: a row shorter than the declared size currently
  produces a ragged array.
- **Add a difficulty choice** by map size instead of picking the map at random.

---

**Author:** Mariah Bork · Computer Science, Univali

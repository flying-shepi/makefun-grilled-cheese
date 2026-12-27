[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/flying-shepi/makefun-grilled-cheese/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b/flying-shepi/makefun-grilled-cheese/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-one-line-recipe-for-the-perfect-grilled-7f00ba6b)

# One-line recipe for the perfect grilled cheese

One sentence, one line, one covered pan: a cheddar-and-gruyere sourdough grilled cheese
with mayo on the outside, a low-and-slow press, and a parmesan frico crust.

## The final recipe

> Spread mayo outside 2 sourdough slices, fill with 50 g sharp cheddar and 30 g gruyere, cook covered on low 4 min, flip and press 3 min; dust the outside with grated parmesan for a crisp frico crust.

**Characters:** 198 / 200 (Unicode code points, one line).

### Why it works

- **Bread:** 2 slices of sourdough, sturdy enough for a long, slow toast.
- **Cheese blend:** 50 g sharp cheddar for bite plus 30 g gruyere for melt and nutty depth.
- **Exterior fat:** mayonnaise instead of butter browns evenly and is easy to spread.
- **Heat and timing:** covered on low for 4 minutes to melt the centre, then flip and
  press for 3 minutes until deep gold and crisp.
- **The trick:** dusting grated parmesan on the mayo-coated outside creates a lacy frico
  crust that shatters when bitten.

## What it does

`main.py` defines the final text once as `MESSAGE`, checks that it fits the 200-character
limit and stays on one line, then prints exactly that line.

If the `MAKEFUN_OUTPUT_DIR` environment variable is set and non-empty, the script also
creates that directory and writes the message bytes to `$MAKEFUN_OUTPUT_DIR/entry.txt`
with UTF-8 encoding and no added newline. When the variable is unset or empty, it only
prints and writes nothing.

## Run

```sh
python main.py
# with the optional output file:
MAKEFUN_OUTPUT_DIR=./out python main.py
```

On PowerShell:

```powershell
$env:MAKEFUN_OUTPUT_DIR = ".\out"
python main.py
```

## Constraints

- Python 3 standard library only.
- No dependencies, no network access, and no extra stdout.
- Plain ASCII text with straight apostrophes.
- Entry metadata lives in `.makefun/owner.json`; the project is MIT licensed.

## License

MIT. See [LICENSE](LICENSE).

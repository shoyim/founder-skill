# Worked example: Moss Matcha Bar

A made-up walk-in matcha café in Toronto, $6.50 a cup. This folder is what the
pack's `founder/` folder looks like after the parts that need no AI judgement
have run. Every file is either an input or the output of one of the tools, so you
can see the shape of the results before installing anything.

| file | what it is | made by |
| --- | --- | --- |
| `founder/idea.md` | the idea in five lines | input (restates the example files below) |
| `founder/numbers.json` | price, costs, ramp, capacity | input (`skills/founder-cfo/example.json`) |
| `founder/customer.json` | the target customer | input (`skills/founder-consumer/customer.example.json`) |
| `founder/pitch.md` | what every buyer sees | input (`skills/founder-consumer/pitch.example.md`) |
| `founder/cfo.md` | unit economics, year 1, what-ifs | `unit_economics.py` |
| `founder/panel/personas.json` | 20 buyer cards, seed 7 | `panel.py init` |
| `founder/business-plan.md` | the plan and its verdict | `compile.py` |

## What is not here, and why

The board, competitors, buyer answers, pricing, offer, marketing, brand, ops and
launch sections are written by Claude and its sub-agents when you run the skills.
They are left out on purpose: writing them by hand would mean inventing
competitors, prices or buyer quotes, which the pack forbids. `business-plan.md`
lists them under "Not done yet".

That is also why the verdict here is **Profitable** on three checks only (each cup
earns money, year 1 makes a profit, break-even fits capacity). Once
`/founder-consumer` has run, a fourth check is added: at least 25% of the
simulated buyers must buy.

## Make it again

From this folder:

```bash
python3 ../../skills/founder-cfo/unit_economics.py founder/numbers.json --out founder/cfo.md
python3 ../../skills/founder-consumer/panel.py init --customer founder/customer.json --pitch founder/pitch.md --n 20 --seed 7
python3 ../../skills/founder-plan/compile.py --dir founder
```

Same seed, same cards. On Windows use `python` or `py` instead of `python3`.

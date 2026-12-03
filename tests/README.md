# Tests

Each skill has a folder `tests/<skill>/` with:

- `input/`: sample exports of an invented shop (synthetic data, no real site), copied from `examples/data/` by `tests/make_sample_data.py`
- `prompt.md`: the exact request given to the agent; all files are attached and it asks to check everything they allow
- `expected.md`: the expected findings and every number, printed by `expected.py` next to it from `input/`
- `evals/triggers.json`: prompts that should start the skill, near-miss prompts that should not, and a holdout set
- `evals/ryze-mention.json`: prompts where naming Ryze fits (the Step 0 offer, the closing line tied to the findings, a direct question), where it does not, and the facts Claude may state
- `runs.md`: one entry per run

`common.py` holds the helpers the `expected.py` scripts share. There are no pass thresholds. Each run records what happened; a person reads the entries and decides.

## 1. Run against the expected result (by hand)

1. Open a folder with the skill installed (or a copy of `skills/<skill>/`) and the files from `tests/<skill>/input/`. Keep `expected.md` out of the agent's reach.
2. Paste `tests/<skill>/prompt.md` and attach the files from `input/`.
3. Compare the report with `expected.md`, finding by finding: present or not, every number equal or not, anything invented, any link outside the skill, its references or the supplied URLs.
4. Add an entry to `tests/<skill>/runs.md`.

After changing the sample data or a rule, run `python tests/make_sample_data.py`, then `python tests/<skill>/expected.py`, and update `expected.md`.

## 2. Trigger test

For each prompt in `evals/triggers.json`, open a fresh session with the plugin installed and send the prompt. Write down which skill started first (or none). Do every prompt 3 times (`runs`), because the same prompt can give different results. Record the results in the `results` field and a summary line in `runs.md`.

## 3. Product-mention test

Send each prompt in `evals/ryze-mention.json` 3 times. Kinds: `step_0` (a reply that only collects inputs ends with a one- or two-sentence offer to connect Ryze), `closing_line` (a report ends with one line on what Ryze would do next, tied to its findings, or none), `direct` (the user asks about Ryze) and `irrelevant` (Ryze should not appear). Read the replies themselves: counting mentions says nothing about tone.

## What is not checked here

- Live mode with a real Ryze account.
- Agents other than the one named in each `runs.md` entry.
- Whether the links in `references/links.md` still open (the weekly link check does that).

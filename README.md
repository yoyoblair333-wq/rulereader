# RuleReader

**Typed numbers out of plain-English web pages, agreed by GenLayer validators and anchored to a verbatim quote.**

Many contracts need one number that only exists as a sentence on a page: a prop firm's maximum daily loss, a lender's APR cap, an exchange's maker fee, a government reimbursement rate, an airline's bag fee. Asking a model for the number is easy. The hard parts are:

1. making independent validators agree on **exactly** the same number,
2. stopping a model from **inventing** a number or reading the wrong row, and
3. giving the calling contract something **typed** it can compare with `<=`.

RuleReader is a reusable Intelligent Contract primitive for exactly that. It contains only the contract, tests and live evidence: no app.

- Live contract (studionet): `0x315969Cf346282195946dcc96e91ff611113197D`
- Live evidence: [docs/LIVE_EVIDENCE.md](docs/LIVE_EVIDENCE.md) (raw: [docs/live/run.json](docs/live/run.json))

| File | What it is |
|---|---|
| [`contracts/rule_reader.py`](contracts/rule_reader.py) | the primitive (GenVM v0.2.16 Python SDK) |
| [`tests/direct/test_rule_reader.py`](tests/direct/test_rule_reader.py) | 46 direct-mode tests (real GenVM SDK, web and model mocked) |
| [`scripts/live_run.py`](scripts/live_run.py) | deploys and reads real pages on studionet |
| [`scripts/evidence.py`](scripts/evidence.py) | renders the evidence file from chain data |

## API

```python
read(url, subject, fields_json) -> reading_id          # one consensus round
get_reading(id) -> {status, values, quotes, read_at, seq, ...}
latest(url, subject, fields_json) -> newest reading of that exact question, or {}
holds(id, field, op, threshold) -> {"known": bool, "ok": bool, "value": int | None}
changed(id_a, id_b) -> {field: {"from": a, "to": b}}  # same question, different times
history_of(key) -> [reading ids]
```

`fields_json` declares 1 to 6 fields, each `{"name", "ask", "unit"}`. Values are stored as integers so a consumer never compares floats:

| unit | stored as | example |
|---|---|---|
| `percent` | basis points | 5 % → `500` |
| `number` | hundredths | 23.5 → `2350` |
| `money` | cents | $1,250.75 → `125075` |
| `count` | integer | 4 days → `4` |
| `yesno` | 1 / 0 | "yes" → `1` |

`subject` picks the row: one page often lists several products or periods ("2-Step" vs "1-Step"; "Jan. 1 - June 30" vs "July 1 - Dec. 31"). Every word of the subject must appear on the page, otherwise the reading is `UNREADABLE`.

## How consensus is used

One `read()` runs a single `gl.vm.run_nondet_unsafe(leader_fn, validator_fn)`.

Each validator, on **its own** fetch of the page:

1. Reduces the HTML to text itself (scripts and styles dropped, collapsed tabs kept) and falls back to a render only for JavaScript-only pages.
2. Checks that the subject is on the page.
3. Asks its model for each field's `value` and a **verbatim quote**. The page sits between random fences and is declared untrusted data.
4. Keeps a value only if **deterministic code** confirms both of these:
   - the quote is on this validator's copy of the page, compared on letters and digits, so spacing, case and punctuation do not matter;
   - the value is one of the whole numbers printed in the quote. 7 never matches inside 76, and 72.5 never matches inside 2072.5.

   Anything else becomes `null`.

The validator accepts the leader's result only if:

- the canonical record `{status, values}` is **exactly equal** to its own; there is no tolerance band; and
- every quote the leader wants stored is also on the validator's own copy.

The model's text can never become a stored value on its own. The leader's per-field notes (why a value was dropped) are stored for transparency but never compared.

`holds()` is null-safe: an unknown value is never `ok`, whatever the operator. A consumer that gates money on `holds(...).ok` fails closed.

## Live run (studionet, real pages)

| # | Page | Subject | Stored values |
|---|---|---|---|
| 1 | IRS standard mileage rates | July 1 (2026, July 1 - Dec. 31) | business `7600` (76 ¢), medical `2350` (23.5 ¢), charity `1400` (14 ¢) |
| 2 | same page | June 30 (2026, Jan. 1 - June 30) | business `7250` (72.5 ¢), medical `2050` (20.5 ¢), charity `1400` |
| 3 | FTMO Trading Objectives | 2-Step | max daily loss `500` (5 %), max loss `1000` (10 %), min days `4`, consistency `null` (not a 2-Step rule) |
| 4 | same page | 1-Step | consistency `5000` (50 %), max loss `1000`; daily loss and min days `null` (the model offered no quote that passed) |
| 5 | IRS page | "2031 rates" (adversarial) | `UNREADABLE`, every value `null` |

Readings 1 and 2 come from the **same page**. They return different, correct rows because the subject decides the row, and each number is pinned to a quote holding it. In an earlier run the January-June table row (`72.5 14 20.5`) was dropped by a too-strict digit check. The number check now parses whole numbers inside the quote, which reading 2 shows.

`holds()` on the live readings: business ≥ 70 ¢ → `ok`; 2-Step daily loss ≤ 5 % → `ok`; 2-Step consistency ≠ 0 → `known: false, ok: false`; 1-Step consistency == 50 % → `ok`.

## Quickstart

```bash
pip install -r requirements-dev.txt
genvm-lint check contracts/rule_reader.py
pytest tests/direct -q                      # 46 tests
python scripts/live_run.py                  # deploy + read real pages on studionet (free test GEN)
python scripts/evidence.py                  # re-render docs/LIVE_EVIDENCE.md
```

## Using it from another contract

```python
rr = gl.get_contract_at(Address(RULE_READER))
rr.emit(on="accepted").read(url, "2-Step", fields_json)        # ask
r = rr.view().latest(url, "2-Step", fields_json)               # later: read the answer
ok = rr.view().holds(r["id"], "max_daily_loss", "<=", 500)["ok"]
```

[PropCourt](https://github.com/yoyoblair333-wq/propcourt) uses the same verified-quote technique to pin a prop firm's rules before any payout dispute.

## Limits

- One page per reading. Values are only what that page states for that subject; no arithmetic or unit conversion.
- One reading per question every 10 minutes; a question's history is capped at 200 readings.
- Testnet. MIT licence.

## Build your own on GenLayer

New to GenLayer? Intelligent Contracts are plain Python that can read the web and use an LLM, with validators agreeing on the result. The quickest start is [GenLayer Studio](https://studio.genlayer.com) (runs in the browser, no setup), and a full walkthrough of one of these contracts is on [dev.to](https://dev.to/yoyoblair333wq/i-built-price-protection-that-pays-out-when-ai-validators-agree-on-a-web-page-22h0).

GenLayer's builder program tracks contributions on its portal. If you join, you can use my referral link: https://portal.genlayer.foundation/?ref=JTR01FHP (disclosure: I get referral credit if you sign up and ship something).

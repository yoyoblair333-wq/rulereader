# Live evidence (GenLayer studionet)

Rendered by `scripts/evidence.py` from [`docs/live/run.json`](live/run.json), which `scripts/live_run.py` wrote from chain data. Studionet is a test network: GEN here has no value. All keys are throwaway test keys.

| Item | Value |
|---|---|
| Contract | `0x315969Cf346282195946dcc96e91ff611113197D` |
| Explorer | https://explorer-studio.genlayer.com/address/0x315969Cf346282195946dcc96e91ff611113197D |
| Network | studionet (chain 61999, https://studio.genlayer.com/api) |
| reader (throwaway key) | `0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d` |

## Transactions

| Step | Tx | Status | Consensus | Execution | Validator votes |
|---|---|---|---|---|---|
| deploy | `0xe94f7c99ad7def656b76c0c241ccaa897ff6f2d96a7f8cb68a246162c0bbd50c` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, idle, idle |
| read #1: IRS mileage, 2026 (July 1 - Dec. 31) | `0x2420dad5600d2279f01e9b6f5caecdab325a32e88dbaab191360b89f4a7efc2a` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, disagree, idle |
| read #2: IRS mileage, 2026 (Jan. 1 - June 30) | `0xb1f5e2f910c46b673ea81f3f979f9a4b665f60abbfa9a4511abae824757d127d` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, idle, idle |
| read #3: FTMO limits, 2-Step | `0x567ec61188f621da2df701453b5b9593ccaebb7e6befbf637e13f168bf32a51f` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, idle, idle |
| read #4: FTMO limits, 1-Step | `0x22a79cad18bf4bd4da6c6f6b3d6b3ad709184cc6c54b50291513e1a3e1c83867` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, idle, idle |
| read #5: adversarial: a subject the page does not have | `0xda878271f571d0bf2f2bacaf952a48b41052f36dc733e9d5b1350dba9b22a188` | FINALIZED | MAJORITY_AGREE | SUCCESS | agree, agree, agree, idle, idle |

## State read back from the contract

### readings

```json
{
 "1": {
  "fields": [
   {
    "ask": "standard mileage rate for business use (self-employed and business), cents per mile",
    "name": "business",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for medical use, cents per mile",
    "name": "medical",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for charitable use, cents per mile",
    "name": "charity",
    "unit": "number"
   }
  ],
  "id": 1,
  "key": "800642d58283754b80615aac2003db15bce60778ecda6b56b8a56d2884f46184",
  "notes": {
   "_page": "6569 chars, model saw 6569",
   "business": "ok",
   "charity": "ok",
   "medical": "ok"
  },
  "quotes": {
   "business": "Self-employed and business: 76 cents/mile",
   "charity": "Charities: 14 cents/mile",
   "medical": "Medical: 23.5 cents/mile"
  },
  "read_at": "2026-11-23T04:39:15Z",
  "requester": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
  "seq": 0,
  "status": "READ",
  "subject": "July 1",
  "url": "https://www.irs.gov/tax-professionals/standard-mileage-rates",
  "values": {
   "business": 7600,
   "charity": 1400,
   "medical": 2350
  }
 },
 "2": {
  "fields": [
   {
    "ask": "standard mileage rate for business use (self-employed and business), cents per mile",
    "name": "business",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for medical use, cents per mile",
    "name": "medical",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for charitable use, cents per mile",
    "name": "charity",
    "unit": "number"
   }
  ],
  "id": 2,
  "key": "923916fc444f4207208f64cde48fdea58e4cf9a33a04a87ad565b8c2871dec0e",
  "notes": {
   "_page": "6569 chars, model saw 6569",
   "business": "ok",
   "charity": "ok",
   "medical": "ok"
  },
  "quotes": {
   "business": "2026 (Jan. 1 \u2013 June 30) 72.5 14 20.5",
   "charity": "2026 (Jan. 1 \u2013 June 30) 72.5 14 20.5",
   "medical": "2026 (Jan. 1 \u2013 June 30) 72.5 14 20.5"
  },
  "read_at": "2026-11-23T04:39:29Z",
  "requester": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
  "seq": 0,
  "status": "READ",
  "subject": "June 30",
  "url": "https://www.irs.gov/tax-professionals/standard-mileage-rates",
  "values": {
   "business": 7250,
   "charity": 1400,
   "medical": 2050
  }
 },
 "3": {
  "fields": [
   {
    "ask": "maximum daily loss, percent of initial capital",
    "name": "max_daily_loss",
    "unit": "percent"
   },
   {
    "ask": "maximum overall loss, percent of initial capital",
    "name": "max_loss",
    "unit": "percent"
   },
   {
    "ask": "minimum number of trading days",
    "name": "min_days",
    "unit": "count"
   },
   {
    "ask": "best day may not exceed this percent of total profit",
    "name": "consistency",
    "unit": "percent"
   }
  ],
  "id": 3,
  "key": "f209c458eb484fd0068f21524bf5f872902b28db10237e8fd8c8470d1b45ab30",
  "notes": {
   "_page": "25960 chars, model saw 14000",
   "consistency": "not stated",
   "max_daily_loss": "ok",
   "max_loss": "ok",
   "min_days": "ok"
  },
  "quotes": {
   "max_daily_loss": "the Maximum Daily Loss Amount , which is 5% of the Initial Simulated Capital.",
   "max_loss": "the Maximum Loss Amount , which is 10% of the Initial Simulated Capital.",
   "min_days": "The Minimum Trading Days rule requires the trader to achieve at least 4 Trading Days."
  },
  "read_at": "2026-11-23T04:39:44Z",
  "requester": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
  "seq": 0,
  "status": "READ",
  "subject": "2-Step",
  "url": "https://ftmo.com/en/trading-objectives/",
  "values": {
   "consistency": null,
   "max_daily_loss": 500,
   "max_loss": 1000,
   "min_days": 4
  }
 },
 "4": {
  "fields": [
   {
    "ask": "maximum daily loss, percent of initial capital",
    "name": "max_daily_loss",
    "unit": "percent"
   },
   {
    "ask": "maximum overall loss, percent of initial capital",
    "name": "max_loss",
    "unit": "percent"
   },
   {
    "ask": "minimum number of trading days",
    "name": "min_days",
    "unit": "count"
   },
   {
    "ask": "best day may not exceed this percent of total profit",
    "name": "consistency",
    "unit": "percent"
   }
  ],
  "id": 4,
  "key": "eb51c58287fa28c37c2407a81c52eca3edc5fee7d12d2bdd5b3805855d6e2de1",
  "notes": {
   "_page": "25960 chars, model saw 14000",
   "consistency": "ok",
   "max_daily_loss": "not stated",
   "max_loss": "ok",
   "min_days": "not stated"
  },
  "quotes": {
   "consistency": "the Consistency rule requires that your Best Day does not represent more than 50% of your total profit .",
   "max_loss": "the Maximum Loss Amount , which is 10% of the Initial Simulated Capital."
  },
  "read_at": "2026-11-23T04:39:59Z",
  "requester": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
  "seq": 0,
  "status": "READ",
  "subject": "1-Step",
  "url": "https://ftmo.com/en/trading-objectives/",
  "values": {
   "consistency": 5000,
   "max_daily_loss": null,
   "max_loss": 1000,
   "min_days": null
  }
 },
 "5": {
  "fields": [
   {
    "ask": "standard mileage rate for business use (self-employed and business), cents per mile",
    "name": "business",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for medical use, cents per mile",
    "name": "medical",
    "unit": "number"
   },
   {
    "ask": "standard mileage rate for charitable use, cents per mile",
    "name": "charity",
    "unit": "number"
   }
  ],
  "id": 5,
  "key": "4817f6cf74f258f80e7cf331c779cafe63a61af93966ea88e51a6719525f171a",
  "notes": {
   "_page": "subject not on page"
  },
  "quotes": {},
  "read_at": "2026-11-23T04:40:41Z",
  "requester": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
  "seq": 0,
  "status": "UNREADABLE",
  "subject": "2031 rates",
  "url": "https://www.irs.gov/tax-professionals/standard-mileage-rates",
  "values": {
   "business": null,
   "charity": null,
   "medical": null
  }
 }
}
```

### holds_examples

```json
{
 "reading 1: business >= 7000 (70 cents/mile)": {
  "known": true,
  "ok": true,
  "value": 7600
 },
 "reading 3: consistency != 0 (unknown -> not ok)": {
  "known": false,
  "ok": false,
  "value": null
 },
 "reading 3: max_daily_loss <= 500 (5 %)": {
  "known": true,
  "ok": true,
  "value": 500
 },
 "reading 4: consistency == 5000 (50 %)": {
  "known": true,
  "ok": true,
  "value": 5000
 }
}
```

### stats

```json
{
 "max_fields": 6,
 "ops": [
  "<",
  "<=",
  "==",
  ">=",
  ">",
  "!="
 ],
 "owner": "0xC38DaF78C7522d01E372F70Ad41E1e86bb25d76d",
 "readings": 5,
 "reread_minutes": 10,
 "schema": "rulereader.v1",
 "units": [
  "percent",
  "number",
  "money",
  "count",
  "yesno"
 ]
}
```

Run finished at 2026-11-23T04:41:09Z.

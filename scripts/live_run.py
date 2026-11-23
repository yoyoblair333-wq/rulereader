#!/usr/bin/env python3
"""
live_run.py - deploy RuleReader to GenLayer studionet and read real pages.

    python scripts/live_run.py [--contract 0x...] [--out docs/live/run.json]

A throwaway key is created (and funded for free with sim_fundAccount) and kept in
.rulereader/keys.json, which is gitignored. Every value written to the output file is
what the chain returned. Re-running resumes: steps with a tx hash are not sent again.

Pages read:
  * IRS standard mileage rates - one page, two 2026 periods with different rates.
  * FTMO Trading Objectives   - one page, several products with different limits.
"""

import argparse
import json
import os
import sys
import time

from eth_account import Account
from genlayer_py import create_account, create_client
from genlayer_py.chains import studionet
from genlayer_py.types import TransactionStatus as S

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = os.path.join(ROOT, ".rulereader", "keys.json")
WEI = 10**18
EXPLORER = "https://explorer-studio.genlayer.com"

IRS = "https://www.irs.gov/tax-professionals/standard-mileage-rates"
MILEAGE = [
    {"name": "business", "ask": "standard mileage rate for business use (self-employed and business), cents per mile", "unit": "number"},
    {"name": "medical", "ask": "standard mileage rate for medical use, cents per mile", "unit": "number"},
    {"name": "charity", "ask": "standard mileage rate for charitable use, cents per mile", "unit": "number"},
]
FTMO = "https://ftmo.com/en/trading-objectives/"
PROP = [
    {"name": "max_daily_loss", "ask": "maximum daily loss, percent of initial capital", "unit": "percent"},
    {"name": "max_loss", "ask": "maximum overall loss, percent of initial capital", "unit": "percent"},
    {"name": "min_days", "ask": "minimum number of trading days", "unit": "count"},
    {"name": "consistency", "ask": "best day may not exceed this percent of total profit", "unit": "percent"},
]
QUESTIONS = [
    ("IRS mileage, 2026 (July 1 - Dec. 31)", IRS, "July 1", MILEAGE),
    ("IRS mileage, 2026 (Jan. 1 - June 30)", IRS, "June 30", MILEAGE),
    ("FTMO limits, 2-Step", FTMO, "2-Step", PROP),
    ("FTMO limits, 1-Step", FTMO, "1-Step", PROP),
    ("adversarial: a subject the page does not have", IRS, "2031 rates", MILEAGE),
]


def say(*a):
    print(*a, flush=True)


def hexs(tx):
    h = tx.hex() if hasattr(tx, "hex") else str(tx)
    return h if h.startswith("0x") else "0x" + h


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (bytes, bytearray)):
        return "0x" + bytes(x).hex()
    if isinstance(x, (str, int, float, bool)) or x is None:
        return x
    return str(x)


def keys():
    os.makedirs(os.path.dirname(KEYS), exist_ok=True)
    if os.path.exists(KEYS):
        with open(KEYS) as fh:
            k = json.load(fh)
    else:
        k = {}
    for role in ("reader",):
        if role not in k:
            k[role] = "0x" + bytes(create_account().key).hex()
    with open(KEYS, "w") as fh:
        json.dump(k, fh)
    return {r: Account.from_key(v) for r, v in k.items()}


def submit(send, attempts=5):
    for i in range(attempts):
        try:
            return send()
        except Exception as e:
            if i == attempts - 1:
                raise
            say(f"  submit failed ({str(e)[:140]}); retrying in 10s")
            time.sleep(10)


def summarize(t):
    cd = t.get("consensus_data") or {}
    votes = sorted((cd.get("votes") or {}).values())
    lr = cd.get("leader_receipt")
    lr = lr[0] if isinstance(lr, list) and lr else (lr or {})
    blob = json.dumps(jsonable(t))
    err = None
    i = blob.find("[EXPECTED]")
    if i >= 0:
        err = blob[i:i + 160].split('"')[0].split("\\")[0]
    return {"status": t.get("status_name"), "result": t.get("result_name"),
            "execution": lr.get("execution_result"), "votes": votes, "error": err}


def wait(client, tx, until=S.ACCEPTED):
    client.wait_for_transaction_receipt(transaction_hash=tx, status=until, interval=5000, retries=360)
    return client.get_transaction(tx)


class Run:
    def __init__(self, path):
        self.path = path
        self.s = json.load(open(path)) if os.path.exists(path) else {}
        self.s.setdefault("network", "studionet (chain 61999, https://studio.genlayer.com/api)")
        self.s.setdefault("steps", [])

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as fh:
            json.dump(jsonable(self.s), fh, indent=1)
            fh.write("\n")

    def do(self, client, label, send):
        for st in self.s["steps"]:
            if st["step"] == label and st.get("tx"):
                say(f"[skip] {label}: {st['tx']}")
                return st
        say(f"[send] {label}")
        tx = hexs(submit(send))
        st = {"step": label, "tx": tx, "sent_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        self.s["steps"].append(st)
        self.save()
        t = wait(client, tx)
        st.update(summarize(t))
        self.save()
        say(f"  {tx} {st['status']} {st['result']} exec={st['execution']} votes={st['votes']} err={st['error']}")
        return st


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--contract")
    ap.add_argument("--out", default=os.path.join(ROOT, "docs", "live", "run.json"))
    a = ap.parse_args()
    k = keys()
    run = Run(a.out)
    c = create_client(chain=studionet, account=k["reader"])
    run.s["roles"] = {"reader": k["reader"].address}
    if not run.s.get("funded_reader"):
        c.fund_account(k["reader"].address, 20 * WEI)
        run.s["funded_reader"] = True
    run.save()
    addr = a.contract or run.s.get("contract")
    if not addr:
        code = open(os.path.join(ROOT, "contracts", "rule_reader.py"), encoding="utf-8").read()
        st = run.do(c, "deploy", lambda: c.deploy_contract(code=code, args=[]))
        t = c.get_transaction(st["tx"])
        addr = (t.get("data") or {}).get("contract_address") or t.get("recipient") or t.get("to_address")
        run.s["contract"] = addr
        run.save()
    run.s["explorer"] = f"{EXPLORER}/address/{addr}"
    say("contract", addr)

    def read(fn, args=None):
        return c.read_contract(address=addr, function_name=fn, args=args or [])

    for i, (label, url, subject, fields) in enumerate(QUESTIONS):
        if read("stats")["readings"] < i + 1:
            run.do(c, f"read #{i + 1}: {label}", lambda url=url, subject=subject, fields=fields: c.write_contract(
                address=addr, function_name="read", args=[url, subject, json.dumps(fields)]))
    n = read("stats")["readings"]
    run.s["readings"] = {str(i): read("get_reading", [i]) for i in range(1, n + 1)}
    # what a consuming contract would ask
    run.s["holds_examples"] = {
        "reading 1: business >= 7000 (70 cents/mile)": read("holds", [1, "business", ">=", 7000]),
        "reading 3: max_daily_loss <= 500 (5 %)": read("holds", [3, "max_daily_loss", "<=", 500]),
        "reading 3: consistency != 0 (unknown -> not ok)": read("holds", [3, "consistency", "!=", 0]),
        "reading 4: consistency == 5000 (50 %)": read("holds", [4, "consistency", "==", 5000]),
    }
    run.s["stats"] = read("stats")
    for st in run.s["steps"]:
        try:
            st["latest"] = summarize(c.get_transaction(st["tx"]))
        except Exception as e:
            st["latest"] = {"error": str(e)[:120]}
    run.s["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    run.save()
    say("wrote", a.out)


if __name__ == "__main__":
    main()

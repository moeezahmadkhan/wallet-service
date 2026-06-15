# wallet-service

A deliberately tiny Python service used as the **target repository** for the
[Relay](https://github.com/moeezahmadkhan/relay-demo) multi-agent pipeline.

It contains one helper, `parse_amount`, with a real (if small) bug and a test
suite that already encodes the correct behaviour. Relay's agents — Planner,
Engineer, Reviewer, and Security — collaborate through [Band](https://band.ai)
to read the issue, write a fix, review it adversarially, and open a PR for a
human to merge.

## Run the tests

```bash
pip install pytest
pytest -q
```

You'll see three passing tests and three failing ones — the failures are the
work item described in [`ISSUE.md`](./ISSUE.md).

## Layout

```
src/wallet.py        the function under repair
tests/test_wallet.py the behavioural spec (3 pass, 3 fail today)
ISSUE.md             the bug report the agents act on
```

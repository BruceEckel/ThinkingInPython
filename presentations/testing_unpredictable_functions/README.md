# Testing Unpredictable Functions: Example Code

The presentation uses one example, `withdraw()`,
which subtracts an amount from a balance stored in the file `balance.txt`.
`bank.py` holds the impure version.
`bank_effects.py` holds the same function on [Stateless](https://github.com/suned/stateless).
`bank_retry.py` imports that `withdraw()` unchanged and wraps it in a retry policy.
`bank_flaky.py` adds `ConnectionError` to the failures `withdraw()` declares, so `retry()` can recover from it.

## Files

| File | Holds | Outline section |
|---|---|---|
| `bank.py` | `withdraw()`, with one line each for its side cause, failure, and side effect | Example Impure Function; What is an Effect? |
| `bank_demo.py` | Two calls of `withdraw(60)`, each printed as a result or an exception name | Example Impure Function |
| `bank_demo_output.txt` | Three runs of `bank_demo.py` with three different outcomes | Example Impure Function |
| `test_bank.py` | A test of the impure `withdraw()` against `balance.txt` | Example Impure Function |
| `impure_test_output.txt` | Two runs of that test: the first passes, the second fails | Example Impure Function |
| `reset.py` | A script that writes `100` to `balance.txt`, for a live run of the impure test | Example Impure Function |
| `bank_effects.py` | The `Account` class that wraps the file, and `withdraw()` with `Need[Account]` and `InsufficientFunds` in its type | Stateless: An Effect Management System for Python; Converting the Impure Function to use Effects |
| `test_bank_effects.py` | Two tests that supply an in-memory `FakeAccount` | Stateless Makes Testing Deterministic |
| `test_output.txt` | Two runs of those tests with the same two passes | Stateless Makes Testing Deterministic |
| `bank_retry.py` | A `PendingDeposit` account whose balance reads 50 and then 100, and `withdraw()` wrapped in `retry()` | |
| `retry_output.txt` | A run of `bank_retry.py` in which the first try fails and the second succeeds | |
| `bank_flaky.py` | A `FlakyAccount` whose first `read()` raises a `ConnectionError`, and `withdraw_remote`, which declares that failure, wrapped in `retry()` | |
| `flaky_output.txt` | A run of `bank_flaky.py` in which the second try succeeds after the server comes back | |
| `record.sh` | The script that regenerates the five transcripts | |
| `pyproject.toml`, `uv.lock` | Stateless 0.6.1, pytest 9.2.0, and `ty` 0.0.107 on Python 3.15 | |

## Commands

Run each command from this folder.
The folder is a uv project of its own, separate from the book's.

| Command | Does |
|---|---|
| `uv run pytest` | Runs the two Stateless tests and skips `test_bank.py` |
| `uv run pytest test_bank.py` | Runs the impure test, which needs a `balance.txt` that holds `100` |
| `uv run python bank_demo.py` | Calls `withdraw(60)` twice against `balance.txt` |
| `uv run python bank_retry.py` | Withdraws 60 from a `PendingDeposit`, with up to three tries one second apart |
| `uv run python bank_flaky.py` | Withdraws 60 from a `FlakyAccount`, with the same retry policy |
| `uv run python reset.py` | Writes `100` to `balance.txt` and prints `balance.txt holds 100` |
| `uv run ty check` | Type-checks every file |

`pyproject.toml` passes `--ignore=test_bank.py` to pytest,
because the impure test passes once and then fails.
A path on the command line overrides that setting.

The editor's checker, Pyrefly, resolves imports from this folder's `.venv`.
On a fresh clone, run `uv sync` here before you open the files,
or the editor reports `stateless` and `pytest` as missing.

## Running the Impure Test Live

Three commands show the impure test passing and then failing:

| Step | Command | Prints |
|---|---|---|
| 1 | `uv run python reset.py` | `balance.txt holds 100` |
| 2 | `uv run pytest test_bank.py` | `1 passed` |
| 3 | `uv run pytest test_bank.py` | `1 failed`, with `bank.InsufficientFunds: 60` |

Step 2 leaves `40` in the file, so run step 1 before each rehearsal.
`impure_test_output.txt` holds a recording of steps 2 and 3, for a slide to show if the terminal fails.
`.gitignore` lists `balance.txt`, which keeps the file a live run leaves behind out of `git status`.

## Transcripts

`bash record.sh` regenerates all five transcripts and removes `balance.txt` when it finishes.
Each `$` line in a transcript is a command the script runs.

| Transcript | Records |
|---|---|
| `bank_demo_output.txt` | `uv run python bank_demo.py` three times: with a balance of 100, with the balance that the first run left, and with no `balance.txt` |
| `test_output.txt` | `uv run pytest -v --no-header` twice |
| `impure_test_output.txt` | `uv run pytest test_bank.py -v --no-header` twice against one `balance.txt`, with no reset between the runs |
| `retry_output.txt` | `uv run python bank_retry.py` once |
| `flaky_output.txt` | `uv run python bank_flaky.py` once |

A new recording changes the elapsed times that pytest reports.
Every other line stays the same.

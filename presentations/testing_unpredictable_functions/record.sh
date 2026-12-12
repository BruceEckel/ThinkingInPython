#!/usr/bin/env bash
# Regenerate the five transcripts: bash record.sh
# Each `$` line in a transcript is echoed here just before the
# command it shows runs. tr removes the carriage returns that
# Python and pytest write on Windows.
set -u
cd "$(dirname "$0")" || exit 1
rm -f balance.txt

DEMO='uv run python bank_demo.py'
TESTS='uv run pytest -v --no-header'
IMPURE='uv run pytest test_bank.py -v --no-header'
RETRY='uv run python bank_retry.py'
FLAKY='uv run python bank_flaky.py'

{
    echo '$ echo 100 > balance.txt'
    echo 100 > balance.txt
    echo "\$ $DEMO"
    $DEMO
    echo
    echo "\$ $DEMO"
    $DEMO
    echo
    echo '$ rm balance.txt'
    rm balance.txt
    echo "\$ $DEMO"
    $DEMO
} 2>&1 | tr -d '\r' > bank_demo_output.txt

{
    echo "\$ $TESTS"
    $TESTS
    echo
    echo "\$ $TESTS"
    $TESTS
} 2>&1 | tr -d '\r' > test_output.txt

{
    echo '$ echo 100 > balance.txt'
    echo 100 > balance.txt
    echo "\$ $IMPURE"
    $IMPURE
    echo
    echo "\$ $IMPURE"
    $IMPURE
} 2>&1 | tr -d '\r' > impure_test_output.txt

{
    echo "\$ $RETRY"
    $RETRY
} 2>&1 | tr -d '\r' > retry_output.txt

{
    echo "\$ $FLAKY"
    $FLAKY
} 2>&1 | tr -d '\r' > flaky_output.txt

rm -f balance.txt

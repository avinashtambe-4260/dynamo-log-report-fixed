#!/bin/bash

# pytest already in the image — dont install stuff here
mkdir -p /logs/verifier

set +e
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
exit_code=$?
set -e

if [ $exit_code -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $exit_code

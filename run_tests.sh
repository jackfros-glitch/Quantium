#!/bin/bash

# activate the virtual environment
source .venv/Scripts/activate

# run the test suite
pytest tests/tests.py

# collect exit code from pytest
# exit code is 0 if all tests pass
PYTEST_EXIT_CODE=$?
exit $PYTEST_EXIT_CODE
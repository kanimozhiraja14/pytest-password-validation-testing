# Password Validation Testing with PyTest

Test cases for a password validator, written with PyTest.

## Validation rules
- Length between 8 and 20 characters
- Must contain at least one digit
- Must be a string

## Testing techniques used
- Valid input testing
- Invalid input testing
- Boundary value testing (7, 8, 20, 21 characters)

## Test cases

| # | Input | Expected | Actual | Status |
|---|-------|----------|--------|--------|
| 1 | abcdefg1 (8 chars) | True | True | Pass |
| 2 | 19 letters + 1 digit (20 chars) | True | True | Pass |
| 3 | abcdef1 (7 chars) | False | False | Pass |
| 4 | 20 letters + 1 digit (21 chars) | False | False | Pass |
| 5 | abcdefgh (no digit) | False | False | Pass |
| 6 | Empty string | False | False | Pass |
| 7 | None | False | False | Pass |
| 8 | 12345678 (number type) | False | False | Pass |

## How to run
pip install pytest
python -m pytest -v

## Result
8 passed
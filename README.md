# ISBN Validator

Validate ISBN-10 and ISBN-13 format and check digits locally. Spaces and hyphens are ignored; ISBN-10 permits `X` as its final check digit. Multiple values can be checked in one run. The tool uses no network or external services.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py isbn_validator.py 0-306-40615-2 978-0-306-40615-7
```

JSON output includes the normalized value, type, validity, and reason. Exit code is `0` only when every supplied value is valid and `1` when any value is invalid.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

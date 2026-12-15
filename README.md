# quzok

A tiny Python checker: locale match for locale identifiers, readable in one sitting.

Locale match checks for locale identifiers (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## The problem

What goes wrong in practice: sorting order depends on locale, not on code point order; and separately, script subtags like zh-Hant matter more than region for Chinese.

## Quick start

```sh
python -m quzok sample.locale
```

From code:

```python
from main import run

code = run(["--stop", "sample.locale"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Checks

- Plural rules vary: some languages have six plural forms.
- Fallback chains decide what a user sees when a translation is missing.
- BCP 47 tags use hyphens while POSIX locales use underscores.
- Number formatting swaps comma and period between locales.

## Setup

```sh
pip install git+https://github.com/tahuq/quzok
```

Zero dependencies; requires Python 3.10 or newer.

## Command-line options

| Option | Effect |
|---|---|
| `--no-output` | only the exit status matters |
| `--from-stdin` | take input on standard input |
| `--json` | emit a JSON array of findings |

## Not supported

No automatic repair of broken locales; they are listed instead.

## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Sorting order depends on locale, not on code point order. Script subtags like zh-Hant matter more than region for Chinese. Plural rules vary: some languages have six plural forms. Fallback chains decide what a user sees when a translation is missing. BCP 47 tags use hyphens while POSIX locales use underscores. Number formatting swaps comma and period between locales.

## Example run

```
[OK] quzok locale=1 sorting order depends on locale, not on code point order
[OK] quzok locale=2 script subtags like zh-Hant matter more than region for Chin
[WARN] quzok locale=3 plural rules vary: some languages have six plural forms
[OK] quzok locale=4 fallback chains decide what a user sees when a translation i
[FIXABLE] quzok locale=5 BCP 47 tags use hyphens while POSIX locales use underscores
[FIXABLE] quzok locale=6 number formatting swaps comma and period between locales
[OK] quzok locale=7 sorting order depends on locale, not on code point order
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Unclear input is flagged rather than interpreted. Results on stdout, errors on stderr. Fails closed; options open it up.

## Releases

- No release yet.

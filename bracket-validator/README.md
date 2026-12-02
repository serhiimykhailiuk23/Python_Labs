# Bracket Validator

A Python package for checking whether brackets in a string are balanced.

## Supported brackets

- Round brackets: `()`
- Curly brackets: `{}`
- Angle brackets: `<>`

## Installation

```bash
pip install bracket-validator-lab-mykhailiuk
```

## Usage

```python
from bracket_validator import validate_brackets, highlight_errors

text = "<div><p>test</p></div>"

validate_brackets(text)
# True
```

If brackets are unbalanced, the function raises `ValueError`:

```python
validate_brackets("({)}")
# ValueError: Дужки незбалансовані на позиціях ...
```

## Highlighting errors

```python
text, markers = highlight_errors("(hello))")

print(text)
print(markers)
```

## Running tests

```bash
python -m unittest discover -s tests -v
```

# Python Assignments

- **Git ID:** SWITCHER-X
- **Matric number:** BHU/26/04/09/0120

## 1. Translation assignment — `translation.py`

Stores 20 English words and their translations in Python dictionaries
(French, Spanish, German). At run time it asks which language to use, loads
that dictionary, prints the translation of all 20 words and exits. An
unrecognised entry prints an invalid-choice message and exits with status 1.

```bash
python3 translation.py
# Select a language to translate to: German
```

Sample run:

```text
Available languages: French, Spanish, German
Select a language to translate to: spanish
  apple -> manzana
   book -> libro
  water -> agua
  ...
```

Validate that every dictionary covers all 20 words:

```bash
python3 translation.py --check
```

Adding a language is one more entry in `DICTIONARIES`; the words list and the
check stay unchanged.

## 2. Group assignment — `stats.py`

One file, three functions:

| Function | Returns |
| --- | --- |
| `get_sum(numbers)` | the sum of the numbers |
| `get_average(numbers)` | the arithmetic mean of the numbers |
| `get_median_and_mode(numbers)` | `(median, mode)` of the numbers |

The median handles both odd and even lengths; the mode is the most frequent
value (first one wins on a tie).

Run it — it prints the sample results and runs its own checks:

```bash
python3 stats.py
# stats.py: checks passed
# sum=49
# average=4.9
# median_and_mode=(4.5, 2)
```

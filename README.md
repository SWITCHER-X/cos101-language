# COS 101 Python Assignments

## Group members

- Awopeju Temitope Sunkanmi - BHU/26/04/10/0029
- Medugu Ayuba Charles - BHU/26/04/09/0120
- Ikechukwu Miracle Akachukwu - BHU/26/04/10/0026
- Jubal Tony Nakale - BHU/26/04/13/0034
- Victory Iniobong Silas - BHU/26/04/09/0121

## 1. Translation

`translation.py` translates 20 common English words into Yoruba, Igbo,
Marghi and Ibibio. Marghi is spoken in Adamawa State, Nigeria. Run the file,
type the language you want, and it prints the words.

A few Marghi words were not in the dictionaries I found, so I used the Hausa
word for those.

```bash
python3 translation.py
```

```text
Languages: Yoruba, Igbo, Marghi, Ibibio
Select a language: igbo
apple -> apụl
book -> akwụkwọ
water -> mmiri
house -> ụlọ
school -> ụlọ akwụkwọ
...
```

Type anything else and it prints an error message.

## 2. Group work

`stats.py` has three functions:

- `get_sum(numbers)` adds up the numbers.
- `get_average(numbers)` divides the sum by the number of items.
- `get_median_and_mode(numbers)` returns the middle value and the most common value.

```python
from stats import get_sum, get_average, get_median_and_mode

numbers = [4, 8, 6, 5, 3, 2, 8, 9, 2, 2]
print(get_sum(numbers))              # 49
print(get_average(numbers))          # 4.9
print(get_median_and_mode(numbers))  # (4.5, 2)
```

# COS 101 Python Assignments

## Group Members

- Awopeju Temitope Sunkanmi — BHU/26/04/10/0029
- Medugu Ayuba Charles — BHU/26/04/09/0120
- Ikechukwu Miracle Akachukwu — BHU/26/04/10/0026
- Jubal Tony Nakale — BHU/26/04/13/0034
- Victory Iniobong Silas — BHU/26/04/09/0121

## Translation Assignment — `translation.py`

The program stores 20 English words and their translations in four Nigerian
languages: Yoruba, Igbo, Margi and Ibibio. It asks for a language, then prints
all 20 translations. An invalid choice prints an error message. Where a Margi
word could not be confirmed, the Hausa word is used.

```bash
python3 translation.py
```

```text
Languages: Yoruba, Igbo, Margi, Ibibio
Select a language: igbo
apple -> apụl
book -> akwụkwọ
water -> mmiri
house -> ụlọ
school -> ụlọ akwụkwọ
...
```

## Group Assignment — `stats.py`

The file contains three functions:

- `get_sum(numbers)` returns the sum of the numbers.
- `get_average(numbers)` returns the average.
- `get_median_and_mode(numbers)` returns the median and the mode.

```python
from stats import get_sum, get_average, get_median_and_mode

numbers = [4, 8, 6, 5, 3, 2, 8, 9, 2, 2]
print(get_sum(numbers))
print(get_average(numbers))
print(get_median_and_mode(numbers))
```

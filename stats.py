"""Group assignment: sum, mean, and median & mode of a list of numbers."""

from collections import Counter


def get_sum(numbers):
    """Return the sum of the numbers."""
    return sum(numbers)


def get_average(numbers):
    """Return the arithmetic mean of the numbers."""
    if not numbers:
        raise ValueError("cannot average an empty list")
    return sum(numbers) / len(numbers)


def get_median_and_mode(numbers):
    """Return (median, mode). On a tie the first most frequent value wins."""
    if not numbers:
        raise ValueError("cannot find median and mode of an empty list")
    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2
    mode = Counter(numbers).most_common(1)[0][0]
    return median, mode


if __name__ == "__main__":
    assert get_sum([1, 2, 3]) == 6
    assert get_average([1, 2, 3, 4]) == 2.5
    assert get_median_and_mode([1, 2, 2, 3]) == (2, 2)        # even length
    assert get_median_and_mode([4, 1, 3, 2])[0] == 2.5        # even median
    assert get_median_and_mode([7, 3, 7, 1, 9]) == (7, 7)     # odd length
    sample = [4, 8, 6, 5, 3, 2, 8, 9, 2, 2]
    print("stats.py: checks passed")
    print(f"sum={get_sum(sample)}")
    print(f"average={get_average(sample)}")
    print(f"median_and_mode={get_median_and_mode(sample)}")

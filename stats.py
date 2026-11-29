from collections import Counter


def get_sum(numbers):
    return sum(numbers)


def get_average(numbers):
    return sum(numbers) / len(numbers)


def get_median_and_mode(numbers):
    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 0:
        median = (ordered[middle - 1] + ordered[middle]) / 2
    else:
        median = ordered[middle]
    mode = Counter(numbers).most_common(1)[0][0]
    return median, mode

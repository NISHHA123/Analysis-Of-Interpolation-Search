import time

# Binary Search
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Interpolation Search
def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low] and target <= arr[high]:

        # If only one element remains
        if low == high:
            if arr[low] == target:
                return low
            return -1

        # Estimate the position
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if arr[pos] == target:
            return pos

        elif arr[pos] < target:
            low = pos + 1

        else:
            high = pos - 1

    return -1


# Dataset sizes
sizes = [1000, 5000, 10000, 50000, 100000]

print(f"{'Size':<10}{'Binary Search (ms)':<25}{'Interpolation Search (ms)':<30}")

for size in sizes:
    # Uniformly distributed sorted array
    arr = list(range(size))

    # Target element (middle element)
    target = arr[size // 2]

    # Measure Binary Search time
    start = time.perf_counter()
    binary_search(arr, target)
    end = time.perf_counter()
    binary_time = (end - start) * 1000

    # Measure Interpolation Search time
    start = time.perf_counter()
    interpolation_search(arr, target)
    end = time.perf_counter()
    interpolation_time = (end - start) * 1000

    # Print results
    print(f"{size:<10}{binary_time:<25.6f}{interpolation_time:<30.6f}")
import time
import random
import sys
def ipsearch(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0
    while low <= high and arr[low] <= target <= arr[high]:
        comparisons += 1
        if low == high:
            if arr[low] == target:
                return low, comparisons
            return -1, comparisons
        pos = low + int(((target - arr[low]) * (high - low))/ (arr[high] - arr[low]))
        if arr[pos] == target:
            return pos, comparisons
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1, comparisons
def binarysearch(arr, target):
    low, high = 0, len(arr) - 1
    comparisons = 0
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons
def performanceanalysis():
    sizes = [1000, 5000, 10000, 50000, 100000]
    print(f"{'Size':>10} {'IS Time(ms)':>14} {'BS Time(ms)':>14} "f"{'IS Comparisons':>16} {'BS Comparisons':>16}")
    print('-' * 75)
    for size in sizes:
        arr = sorted(random.sample(range(size * 10), size))
        target = arr[random.randint(0, size - 1)]
        start = time.perf_counter()
        for _ in range(100):
            idx_is, comp_is = ipsearch(arr, target)
        is_time = (time.perf_counter() - start) / 100 * 1000
        start = time.perf_counter()
        for _ in range(100):
            idx_bs, comp_bs = binarysearch(arr, target)
        bs_time = (time.perf_counter() - start) / 100 * 1000
        print(f"{size:>10} {is_time:>14.4f} {bs_time:>14.4f} "f"{comp_is:>16} {comp_bs:>16}")
 
arr = [1,11,21,31,41,51,61,71,81,91,101,111]
target = 31
idx, comps = ipsearch(arr, target)
print(f"Array: {arr}")
print(f"Searching for: {target}")
print(f"Found at index: {idx}, Comparisons: {comps}")
print()
performanceanalysis() 
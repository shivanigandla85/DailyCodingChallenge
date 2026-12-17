#Given an array, return an array where each element is the product of all other elements. Do not use division.

arr = list(map(int, input().split()))

n = len(arr)
result = [1] * n

prefix = 1

for i in range(n):
    result[i] = prefix
    prefix *= arr[i]

suffix = 1

for i in range(n-1, -1, -1):
    result[i] *= suffix
    suffix *= arr[i]

print(result)


#Given an integer n, count numbers from 0 to 10ⁿ - 1 that have no repeated digits.

n = int(input())

if n == 0:
    print(1)
else:
    total = 10
    unique = 9
    available = 9

    for i in range(2, min(n, 10) + 1):
        unique *= available
        total += unique
        available -= 1

    print(total)


#Print a diamond number pattern for n = 4.

n = int(input())

for i in range(1, n + 1):
    print(" " * (n - i), end="")

    for j in range(1, i + 1):
        print(j, end="")

    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()

for i in range(n - 1, 0, -1):
    print(" " * (n - i), end="")

    for j in range(1, i + 1):
        print(j, end="")

    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()



#Find the smallest substring of s containing all characters of t, including duplicates.

from collections import Counter

s = input()
t = input()

need = Counter(t)
window = {}

left = 0
required = len(need)
formed = 0

min_len = float('inf')
start = 0

for right in range(len(s)):

    char = s[right]
    window[char] = window.get(char, 0) + 1

    if char in need and window[char] == need[char]:
        formed += 1

    while formed == required:

        if right - left + 1 < min_len:
            min_len = right - left + 1
            start = left

        left_char = s[left]
        window[left_char] -= 1

        if left_char in need and window[left_char] < need[left_char]:
            formed -= 1

        left += 1

if min_len == float('inf'):
    print("")
else:
    print(s[start:start + min_len])


#Given two sorted arrays, find their combined median.

def find_median(a, b):

    if len(a) > len(b):
        a, b = b, a

    m = len(a)
    n = len(b)

    low = 0
    high = m

    while low <= high:

        i = (low + high) // 2
        j = (m + n + 1) // 2 - i

        left_a = float('-inf') if i == 0 else a[i-1]
        right_a = float('inf') if i == m else a[i]

        left_b = float('-inf') if j == 0 else b[j-1]
        right_b = float('inf') if j == n else b[j]

        if left_a <= right_b and left_b <= right_a:

            if (m + n) % 2:
                return float(max(left_a, left_b))

            return (
                max(left_a, left_b) +
                min(right_a, right_b)
            ) / 2

        elif left_a > right_b:
            high = i - 1

        else:
            low = i + 1


arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))

print(find_median(arr1, arr2))

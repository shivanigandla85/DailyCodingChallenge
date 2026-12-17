#Find an element that is greater than its neighbours. Return its index.

arr = list(map(int, input().split()))
left = 0
right = len(arr) - 1
while left < right:
    mid = (left + right) // 2
    if arr[mid] < arr[mid + 1]:
        left = mid + 1
    else:
        right = mid
print(left)


#Integer to Roman
#Convert a given integer into Roman numerals.

n = int(input())
values = [
    1000, 900, 500, 400, 100, 90,
    50, 40, 10, 9, 5, 4, 1
]
symbols = [
    "M", "CM", "D", "CD", "C", "XC",
    "L", "XL", "X", "IX", "V", "IV", "I"
]
result = ""
for i in range(len(values)):
    while n >= values[i]:
        result += symbols[i]
        n -= values[i]
print(result)


#Rotate Matrix by 90 Degrees
#Rotate an N × N matrix clockwise by 90 degrees.

n = int(input())

matrix = []

for i in range(n):
    matrix.append(list(map(int, input().split())))

for i in range(n):
    for j in range(i + 1, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

for row in matrix:
    row.reverse()

for row in matrix:
    print(*row)


#Compress consecutive repeated characters by writing each character followed by its frequency.

s = input()

result = ""
count = 1

for i in range(1, len(s)):
    if s[i] == s[i-1]:
        count += 1
    else:
        result += s[i-1] + str(count)
        count = 1

if s:
    result += s[-1] + str(count)

print(result)


#A sorted array is rotated at an unknown position. Find the index of a given target using binary search.

arr = list(map(int, input().split()))
target = int(input())

left = 0
right = len(arr) - 1

ans = -1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        ans = mid
        break

    if arr[left] <= arr[mid]:
        if arr[left] <= target < arr[mid]:
            right = mid - 1
        else:
            left = mid + 1

    else:
        if arr[mid] < target <= arr[right]:
            left = mid + 1
        else:
            right = mid - 1

print(ans)



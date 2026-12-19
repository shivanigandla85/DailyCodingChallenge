#An element is called a leader if it is greater than all elements to its right. The last element is always a leader.
arr = [16, 17, 4, 3, 5, 2]

leaders = []
max_right = arr[-1]

leaders.append(max_right)

for i in range(len(arr)-2, -1, -1):
    if arr[i] > max_right:
        leaders.append(arr[i])
        max_right = arr[i]

print(leaders[::-1])


#A number is called a Strong Number if the sum of the factorials of its digits equals the original number.
import math

n = int(input())
temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total += math.factorial(digit)
    temp //= 10

if total == n:
    print("Strong Number")
else:
    print("Not Strong Number")



#Diamond Number Pattern
n = 4

for i in range(1, n+1):
    print(" " * (n-i), end="")

    for j in range(1, i+1):
        print(j, end="")

    for j in range(i-1, 0, -1):
        print(j, end="")

    print()

for i in range(n-1, 0, -1):
    print(" " * (n-i), end="")

    for j in range(1, i+1):
        print(j, end="")

    for j in range(i-1, 0, -1):
        print(j, end="")

    print()


#Given a string, compress consecutive repeated characters by writing the character followed by its count.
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



#A sorted array is rotated at some pivot. Find the index of a given target using binary search.

arr = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(arr) - 1

while left <= right:
    mid = (left + right) // 2

    if arr[mid] == target:
        print(mid)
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
else:
    print(-1)
    
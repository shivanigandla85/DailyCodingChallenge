#Check Whether a Number Is a Duck Number
n = input("Enter number: ")

if n[0] != '0' and '0' in n:
    print("Duck Number")
else:
    print("Not a Duck Number")


#Find the Longest Palindromic Substring
s = input("Enter string: ")

longest = ""

for i in range(len(s)):
    for j in range(i, len(s)):
        sub = s[i:j + 1]

        if sub == sub[::-1] and len(sub) > len(longest):
            longest = sub

print(longest)

#Find the Diagonal Difference of a Matrix

n = int(input("Enter matrix size: "))

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

primary = 0
secondary = 0

for i in range(n):
    primary += matrix[i][i]
    secondary += matrix[i][n - 1 - i]

print(abs(primary - secondary))

#Find the Minimum Number of Jumps to Reach the End

arr = list(map(int, input().split()))

n = len(arr)

if n <= 1:
    print(0)
else:
    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(n - 1):

        farthest = max(farthest, i + arr[i])

        if i == current_end:
            if farthest == current_end:
                jumps = -1
                break

            jumps += 1
            current_end = farthest

            if current_end >= n - 1:
                break

    print(jumps)

#Find the Median of Two Sorted Arrays

a = list(map(int, input("First array: ").split()))
b = list(map(int, input("Second array: ").split()))

i = 0
j = 0
merged = []

while i < len(a) and j < len(b):

    if a[i] < b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

merged.extend(a[i:])
merged.extend(b[j:])

n = len(merged)

if n % 2 == 1:
    median = merged[n // 2]
else:
    median = (merged[n // 2 - 1] + merged[n // 2]) / 2

print(median)


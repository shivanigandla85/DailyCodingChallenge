#Find the Leaders in a Circular Array
arr = list(map(int, input().split()))
n = len(arr)

leaders = []

for i in range(n):
    is_leader = True

    for j in range(1, n):
        index = (i + j) % n

        if arr[i] <= arr[index]:
            is_leader = False
            break

    if is_leader:
        leaders.append(arr[i])

print(leaders)



#Check Whether a Number Is a Pronic Number

n = int(input("Enter number: "))

found = False

for i in range(n + 1):
    if i * (i + 1) == n:
        found = True
        break

if found:
    print("Pronic Number")
else:
    print("Not a Pronic Number")


#Print a Number Spiral Pattern

n = int(input("Enter size: "))

matrix = [[0] * n for _ in range(n)]

top, bottom = 0, n - 1
left, right = 0, n - 1
num = 1

while top <= bottom and left <= right:

    for j in range(left, right + 1):
        matrix[top][j] = num
        num += 1
    top += 1

    for i in range(top, bottom + 1):
        matrix[i][right] = num
        num += 1
    right -= 1

    if top <= bottom:
        for j in range(right, left - 1, -1):
            matrix[bottom][j] = num
            num += 1
        bottom -= 1

    if left <= right:
        for i in range(bottom, top - 1, -1):
            matrix[i][left] = num
            num += 1
        left += 1

for row in matrix:
    print(*row)


#Check Whether a String Is a Valid Shuffle

s1 = input("First string: ")
s2 = input("Second string: ")
s3 = input("Combined string: ")

m, n = len(s1), len(s2)

if len(s3) != m + n:
    print("Invalid Shuffle")
else:
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True

    for i in range(m + 1):
        for j in range(n + 1):

            if i > 0 and s1[i - 1] == s3[i + j - 1]:
                dp[i][j] |= dp[i - 1][j]

            if j > 0 and s2[j - 1] == s3[i + j - 1]:
                dp[i][j] |= dp[i][j - 1]

    print("Valid Shuffle" if dp[m][n] else "Invalid Shuffle")


#Find the Maximum Sum of a Circular Subarray
arr = list(map(int, input().split()))

total = sum(arr)

max_sum = min_sum = 0
max_end = min_end = 0

for num in arr:
    max_end = max(num, max_end + num)
    max_sum = max(max_sum, max_end)

    min_end = min(num, min_end + num)
    min_sum = min(min_sum, min_end)

if max_sum < 0:
    print(max_sum)
else:
    print(max(max_sum, total - min_sum))
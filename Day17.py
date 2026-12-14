#Intersection of Two Arrays

arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))
result = []
for x in arr1:
    if x in arr2 and (result.count(x) < min(arr1.count(x), arr2.count(x))):
        result.append(x)
print(result)

#Digital Root

n = int(input())
while n >= 10:
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    n = total
print(n)

#Transpose of a Matrix

rows = int(input())
cols = int(input())
matrix = []
for i in range(rows):
    matrix.append(list(map(int, input().split())))
for j in range(cols):
    for i in range(rows):
        print(matrix[i][j], end=" ")
    print()


#Minimum Insertions to Make a Palindrome

s = input()
rev = s[::-1]
n = len(s)
dp = [[0] * (n + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if s[i-1] == rev[j-1]:
            dp[i][j] = 1 + dp[i-1][j-1]
        else:
            dp[i][j] = max(dp[i-1][j], dp[i][j-1])
print(n - dp[n][n])


#Longest Subarray with Equal 0s and 1s

arr = list(map(int, input().split()))
count = 0
first = {0: -1}
max_len = 0
for i in range(len(arr)):
    if arr[i] == 0:
        count -= 1
    else:
        count += 1

    if count in first:
        max_len = max(max_len, i - first[count])
    else:
        first[count] = i
print(max_len)

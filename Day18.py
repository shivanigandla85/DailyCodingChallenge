#Product of Three Largest Numbers

arr = list(map(int, input().split()))
arr.sort()
n = len(arr)
ans = max(
    arr[n-1] * arr[n-2] * arr[n-3],
    arr[0] * arr[1] * arr[n-1]
)
print(ans)


#Count Set Bits

n = int(input())
count = 0
while n > 0:
    count += n % 2
    n //= 2
print(count)

#Matrix – Diagonal Difference

n = int(input())
matrix = []
for i in range(n):
    matrix.append(list(map(int, input().split())))
primary = 0
secondary = 0
for i in range(n):
    primary += matrix[i][i]
    secondary += matrix[i][n-1-i]
print(abs(primary - secondary))


#Longest Common Prefix

words = input().split()
prefix = words[0]
for word in words[1:]:
    while not word.startswith(prefix):
        prefix = prefix[:-1]
        if prefix == "":
            break
print(prefix)


#Next Greater Element

arr = list(map(int, input().split()))
stack = []
result = [-1] * len(arr)
for i in range(len(arr)-1, -1, -1):
    while stack and stack[-1] <= arr[i]:
        stack.pop()
    if stack:
        result[i] = stack[-1]
    stack.append(arr[i])
print(result)

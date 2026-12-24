#Leaders in an Array
arr = list(map(int, input().split()))

leaders = []
max_right = float('-inf')

for i in range(len(arr)-1, -1, -1):
    if arr[i] > max_right:
        leaders.append(arr[i])
        max_right = arr[i]

leaders.reverse()
print(leaders)


#Keith Number
n = int(input("Enter number: "))

digits = [int(x) for x in str(n)]
k = len(digits)

sequence = digits.copy()

while sequence[-1] < n:
    next_num = sum(sequence[-k:])
    sequence.append(next_num)

if sequence[-1] == n:
    print("Keith Number")
else:
    print("Not a Keith Number")


#Run-Length Encoding
s = input("Enter string: ")

result = ""
count = 1

for i in range(1, len(s)):
    if s[i] == s[i-1]:
        count += 1
    else:
        result += s[i-1] + str(count)
        count = 1

if len(s) > 0:
    result += s[-1] + str(count)

print(result)

#Longest Increasing Subsequence
arr = list(map(int, input().split()))

n = len(arr)
dp = [1] * n

for i in range(n):
    for j in range(i):
        if arr[i] > arr[j]:
            dp[i] = max(dp[i], dp[j] + 1)

print(max(dp) if dp else 0)



#Inverted Pascal's Triangle
n = int(input("Enter rows: "))

for i in range(n-1, -1, -1):
    print(" " * (n-1-i), end="")

    num = 1

    for j in range(i+1):
        print(num, end=" ")
        num = num * (i-j) // (j+1)

    print()
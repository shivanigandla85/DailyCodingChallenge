#Sort an Array of 0s, 1s and 2s

arr = list(map(int, input().split()))
low = 0
mid = 0
high = len(arr) - 1
while mid <= high:
    if arr[mid] == 0:
        arr[low], arr[mid] = arr[mid], arr[low]
        low += 1
        mid += 1
    elif arr[mid] == 1:
        mid += 1
    else:
        arr[mid], arr[high] = arr[high], arr[mid]
        high -= 1
print(arr)




#UGLY number
#An ugly number is a positive number whose prime factors are only 2, 3 and 5. Find the nth ugly number.

n = int(input())
ugly = [1]
i2 = i3 = i5 = 0
for i in range(1, n):
    next_num = min(
        ugly[i2] * 2,
        ugly[i3] * 3,
        ugly[i5] * 5
    )
    ugly.append(next_num)
    if next_num == ugly[i2] * 2:
        i2 += 1
    if next_num == ugly[i3] * 3:
        i3 += 1
    if next_num == ugly[i5] * 5:
        i5 += 1
print(ugly[n-1])


#Pascal's Triangle


n = int(input())
row = [1]
for i in range(n):
    print(" " * (n-i-1), end="")
    print(*row)
    new_row = [1]
    for j in range(len(row)-1):
        new_row.append(row[j] + row[j+1])
    new_row.append(1)
    row = new_row


#Check Isomorphic Strings

s = input()
t = input()
def isomorphic(s, t):
    if len(s) != len(t):
        return False
    map1 = {}
    map2 = {}
    for a, b in zip(s, t):
        if a in map1 and map1[a] != b:
            return False
        if b in map2 and map2[b] != a:
            return False
        map1[a] = b
        map2[b] = a
    return True
print(isomorphic(s, t))


#Given a list of coin denominations and a target amount, find the minimum number of coins required to make that amount. Each coin can be used unlimited times.
#minimum coins

coins = list(map(int, input().split()))
amount = int(input())
dp = [float('inf')] * (amount + 1)
dp[0] = 0
for i in range(1, amount + 1):
    for coin in coins:

        if coin <= i:
            dp[i] = min(
                dp[i],
                dp[i-coin] + 1
            )
if dp[amount] == float('inf'):
    print(-1)
else:
    print(dp[amount])

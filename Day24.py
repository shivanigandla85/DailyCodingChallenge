#Second Most Frequent Element
arr = [4, 4, 5, 5, 5, 6, 6, 7]

freq = {}

for num in arr:
    freq[num] = freq.get(num, 0) + 1

sorted_freq = sorted(freq.items(), key=lambda x: (-x[1], x[0]))

if len(sorted_freq) < 2:
    print(-1)
else:
    print(sorted_freq[1][0])



#Twisted Prime Number

n = int(input())

def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False

    return True

reverse = int(str(n)[::-1])

if is_prime(n) and is_prime(reverse):
    print("Twisted Prime")
else:
    print("Not Twisted Prime")


#Butterfly Star Pattern
n = 4

for i in range(1, n+1):
    print("*" * i + " " * (2*(n-i)) + "*" * i)

for i in range(n, 0, -1):
    print("*" * i + " " * (2*(n-i)) + "*" * i)


#Remove Consecutive Duplicate Characters

s = input()

result = ""

for i in range(len(s)):
    if i == 0 or s[i] != s[i-1]:
        result += s[i]

print(result)

#Longest Bitonic Subsequence

arr = [1, 11, 2, 10, 4, 5, 2, 1]

n = len(arr)

inc = [1] * n
dec = [1] * n

for i in range(n):
    for j in range(i):
        if arr[j] < arr[i]:
            inc[i] = max(inc[i], inc[j] + 1)

for i in range(n-1, -1, -1):
    for j in range(i+1, n):
        if arr[j] < arr[i]:
            dec[i] = max(dec[i], dec[j] + 1)

ans = 0

for i in range(n):
    ans = max(ans, inc[i] + dec[i] - 1)

print(ans)


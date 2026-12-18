#An index where the sum of elements on the left equals the sum of elements on the right.
arr = [1, 3, 5, 2, 2]

for i in range(len(arr)):
    left = sum(arr[:i])
    right = sum(arr[i+1:])

    if left == right:
        print(i)
        break
else:
    print(-1)




#A number is happy if repeatedly adding the squares of its digits eventually gives 1.
n = int(input())
seen = set()

while n != 1 and n not in seen:
    seen.add(n)
    total = 0

    while n > 0:
        digit = n % 10
        total += digit ** 2
        n //= 10

    n = total

if n == 1:
    print("Happy Number")
else:
    print("Not a Happy Number")





#Print Pascal's triangle for N rows.
n = int(input())

for i in range(n):
    num = 1
    print(" " * (n-i), end="")

    for j in range(i+1):
        print(num, end=" ")
        num = num * (i-j) // (j+1)

    print()





#Two strings are isomorphic if each character in the first string can be replaced consistently to get the second string.
s1 = input()
s2 = input()

if len(s1) != len(s2):
    print("Not Isomorphic")
else:
    d1 = {}
    d2 = {}
    result = True

    for a, b in zip(s1, s2):
        if a in d1 and d1[a] != b:
            result = False
            break

        if b in d2 and d2[b] != a:
            result = False
            break

        d1[a] = b
        d2[b] = a

    print("Isomorphic" if result else "Not Isomorphic")






#Find the element that appears more than n/2 times in an array.
arr = [2, 2, 1, 1, 2, 2, 2]

candidate = None
count = 0

for num in arr:
    if count == 0:
        candidate = num

    if num == candidate:
        count += 1
    else:
        count -= 1

if arr.count(candidate) > len(arr) // 2:
    print(candidate)
else:
    print(-1)

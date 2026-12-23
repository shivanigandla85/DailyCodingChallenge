#Find the Equilibrium Index

arr = list(map(int, input().split()))

total = sum(arr)
left_sum = 0

for i in range(len(arr)):
    right_sum = total - left_sum - arr[i]

    if left_sum == right_sum:
        print(i)
        break

    left_sum += arr[i]
else:
    print(-1)


#Maximum Consecutive Ones

arr = list(map(int, input().split()))

count = 0
maximum = 0

for num in arr:
    if num == 1:
        count += 1
        maximum = max(maximum, count)
    else:
        count = 0

print(maximum)

#Pascal's Triangle

n = int(input("Enter rows: "))

for i in range(n):
    print(" " * (n - i), end="")

    num = 1

    for j in range(i + 1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)

    print()


    #Check Whether Two Strings Are Isomorphic
    s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) != len(s2):
    print("Not Isomorphic")
else:
    map1 = {}
    map2 = {}
    result = True

    for a, b in zip(s1, s2):
        if a in map1 and map1[a] != b:
            result = False
            break

        if b in map2 and map2[b] != a:
            result = False
            break

        map1[a] = b
        map2[b] = a

    print("Isomorphic" if result else "Not Isomorphic")



#Find the Minimum Size Subarray Sum
target = int(input("Enter target: "))
arr = list(map(int, input("Enter array: ").split()))

left = 0
total = 0
minimum = float('inf')

for right in range(len(arr)):
    total += arr[right]

    while total >= target:
        minimum = min(minimum, right - left + 1)
        total -= arr[left]
        left += 1

print(0 if minimum == float('inf') else minimum)
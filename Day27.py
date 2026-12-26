#Find the Difference Between Two Arrays
a = list(map(int, input("Enter first array: ").split()))
b = list(map(int, input("Enter second array: ").split()))

result = []

for num in a:
    if num not in b and num not in result:
        result.append(num)

print(result)



#Trimorphic Number

n = int(input("Enter number: "))

cube = n ** 3
temp = n
divisor = 1

while temp > 0:
    divisor *= 10
    temp //= 10

if cube % divisor == n:
    print("Trimorphic Number")
else:
    print("Not a Trimorphic Number")



#Hourglass Star Pattern
n = int(input("Enter rows: "))

for i in range(n):
    print(" " * i + "*" * (2 * (n - i) - 1))

for i in range(n - 2, -1, -1):
    print(" " * i + "*" * (2 * (n - i) - 1))


#Longest Substring Without Repeating Characters

s = input("Enter string: ")

seen = {}
left = 0
maximum = 0

for right in range(len(s)):
    if s[right] in seen and seen[s[right]] >= left:
        left = seen[s[right]] + 1

    seen[s[right]] = right

    maximum = max(maximum, right - left + 1)

print(maximum)


#Find a Peak Element Using Binary Search

arr = list(map(int, input("Enter array: ").split()))

left = 0
right = len(arr) - 1

while left < right:
    mid = (left + right) // 2

    if arr[mid] < arr[mid + 1]:
        left = mid + 1
    else:
        right = mid

print(left)


#Find All Pairs with a Given Difference
arr = list(map(int, input("Enter array: ").split()))
k = int(input("Enter difference: "))

result = []

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if abs(arr[i] - arr[j]) == k:
            pair = tuple(sorted((arr[i], arr[j])))

            if pair not in result:
                result.append(pair)

result.sort()
print(result)


#Pronic Number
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



#Alphabet Butterfly Pattern

n = int(input("Enter rows: "))

for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + j), end="")

    spaces = 2 * (n - i)

    print(" " * spaces, end="")

    for j in range(i - 1, -1, -1):
        print(chr(65 + j), end="")

    print()

for i in range(n, 0, -1):
    for j in range(i):
        print(chr(65 + j), end="")

    spaces = 2 * (n - i)

    print(" " * spaces, end="")

    for j in range(i - 1, -1, -1):
        print(chr(65 + j), end="")

    print()



#Check Whether One String Is a Subsequence of Another
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

i = 0

for ch in s2:
    if i < len(s1) and s1[i] == ch:
        i += 1

if i == len(s1):
    print(True)
else:
    print(False)


#Trapping Rain Water**********
arr = list(map(int, input("Enter heights: ").split()))

left = 0
right = len(arr) - 1

left_max = 0
right_max = 0

water = 0

while left < right:

    if arr[left] < arr[right]:

        if arr[left] >= left_max:
            left_max = arr[left]
        else:
            water += left_max - arr[left]

        left += 1

    else:

        if arr[right] >= right_max:
            right_max = arr[right]
        else:
            water += right_max - arr[right]

        right -= 1

print(water)
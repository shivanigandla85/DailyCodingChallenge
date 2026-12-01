# Decimal to Binary
n = int(input("Enter a number: "))
binary = ""
while n > 0:
    rem = n % 2
    binary = str(rem) + binary
    n = n // 2
print(binary)


# First Letter of Each Word
s=input("Enter a string: ")
words = s.split()
first_letters = [word[0] for word in words]
print("".join(first_letters))




# Find the intersection of two arrays
arr1=list(map(int,input("Enter first array: ").split()))
arr2=list(map(int,input("Enter second array: ").split()))
set1=set(arr1)
set2=set(arr2)
intersection = list(set1.intersection(set2))
print(intersection)



# Find the pair with the smallest difference
arr=list(map(int,input("Enter array: ").split()))
arr.sort()
min_diff = float('inf')
pair = None
for i in range(len(arr) - 1):
    diff = arr[i + 1] - arr[i]
    if diff < min_diff:
        min_diff = diff
        pair = (arr[i], arr[i + 1])
print(pair)



# Remove all spaces from a string
s = input("Enter a string: ")
s = s.replace(" ", "")
print(s)

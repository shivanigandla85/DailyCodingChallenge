#Find the first repeated element in an array
arr=list(map(int,input("enter arr: ").split()))
count=0
for i in range(len(arr)):
    if arr[i] in arr[:i]:
        print(arr[i])



#Find the difference between the sum of even and odd elements in an array.
arr=list(map(int,input("enter arr: ").split()))
es=0
os=0
for i in range(len(arr)):
    if arr[i] %2==0:
        es+=arr[i]
    else:
        os+=arr[i]
print(es)
print(os)
print(abs(es-os))



# Find the maximum difference between two elements in an array
arr=list(map(int,input("enter arr: ").split()))
min_price=arr[0]
max_diff=0
for i in range(1, len(arr)):
    diff = arr[i] - min_price
    if diff > max_diff:
        max_diff = diff
    if arr[i] < min_price:
        min_price = arr[i]
print( max_diff)


#Reverse each word in a sentence
s = input("Enter a sentence: ")
words = s.split()
rev = []
for i in words:
    rev.append(i[::-1])
result = " ".join(rev)
print(result)


#Find the equilibrium index of an array
arr = list(map(int, input("Enter array: ").split()))
for i in range(len(arr)):
    left = sum(arr[:i])
    right = sum(arr[i+1:])
    if left == right:
        print("Equilibrium index:", i)
        break
else:
    print("No equilibrium index")
#Rotate Array by K Positions
arr=list(map(int,input("enter arr: ").split()))
k=int(input("enter k value: "))
temp=[]
for i in range(k):
    last=arr.pop()
    arr.insert(0,last)
print(arr)



#longest consecutive sequence
arr=list(map(int,input("enter arr: ").split()))
new=sorted(set(arr))
count=1
max_count=1
for i in range(len(new)-1):
    if new[i+1]==new[i]+1:
        count+=1
    else:
        count =1
    max_count=max(count, max_count)
print(max_count)


# #Valid Parentheses***********
s = input("Enter brackets: ")
stack = []
pairs = {')': '(', '}': '{', ']': '['}
for ch in s:
    if ch in "({[":
        stack.append(ch)

    elif ch in ")}]":
        if not stack or stack.pop() != pairs[ch]:
            print("Invalid")
            break
else:
    if not stack:
        print("Valid")
    else:
        print("Invalid")

#Maximum Product Subarray
arr=list(map(int,input("enter arr: ").split()))
current_p = arr[0]
max_p = arr[0]

for i in range(1, len(arr)):
    current_p = max(arr[i], current_p * arr[i])
    max_p = max(current_p, max_p)

print(max_p)


#Product of Array Except Self
arr = list(map(int, input("Enter array: ").split()))
result = [1] * len(arr)
left = 1
for i in range(len(arr)):
    result[i] = left
    left *= arr[i]
right = 1
for i in range(len(arr)-1, -1, -1):
    result[i] *= right
    right *= arr[i]
print(result)
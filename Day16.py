#Move all negative numbers to the beginning and positive numbers to the end of the array
arr=list(map(int,input("Enter array: ").split()))
negative=[]
positive=[]
for i in arr:
    if i<0:
        negative.append(i)
    else:
        positive.append(i)
print(negative+positive)


#LCM (Least Common Multiple) with two numbers without using function
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
lcm=max(num1,num2)
while True:
    if lcm%num1==0 and lcm%num2==0:
        break
    lcm+=1
print("LCM of", num1, "and", num2, "is:", lcm)




#Check whether two strings are rotations of each other
str1=input("Enter first string: ")
str2=input("Enter second string: ")
if len(str1)==len(str2):
    if str2 in str1+str1:
        print("Strings are rotations of each other")
    else:
        print("Strings are not rotations of each other")
else:
    print("Strings are not rotations of each other")



#An element is called a leader if it is greater than all elements to its right
arr=list(map(int,input("Enter array: ").split()))
leaders=[]
for i in range(len(arr)):
    is_leader = True
    for j in range(i + 1, len(arr)):
        if arr[i] <= arr[j]:
            is_leader = False
            break
    if is_leader:
        leaders.append(arr[i])
print("Leaders in the array are:", leaders)


#Find Equilibrium Index
arr=list(map(int,input("Enter array: ").split()))
equilibrium_indices = []
for i in range(len(arr)):
    left_sum = sum(arr[:i])
    right_sum = sum(arr[i+1:])
    if left_sum == right_sum:
        equilibrium_indices.append(i)
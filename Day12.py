
#Maximum Subarray Sum

arr=list(map(int,input("enter array: ").split()))
current_sum=arr[0]
max_sum=arr[0]
for i in range(1,len(arr)):
    current_sum=max(arr[i],current_sum+arr[i])
    max_sum=max(current_sum,max_sum)
print(max_sum)


#pattern printing
n=int(input("enter num: "))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()


#Second Most Frequent Character
s=input("enter string: ")
freq={}
for ch in s:
    freq[ch]=s.count(ch)
first=max(freq.values())
second=0
for ch in freq:
    if freq[ch]< first and freq[ch] > second:
        second=freq[ch]
for ch in freq:
    if freq[ch]==second:
        print(ch)
        break



#Character Frequency
s=input("enter string: ")
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
for ch in freq:
    print(ch,":",freq[ch])


#leap year
n=int(input("enter a year: "))
if n%400==0 or (n%4==0 or n%100!=0):
    print("leap year")
else:
    print("not leap year")
#Balanced Sum
arr = list(map(int, input("Enter array: ").split()))
even_sum = sum(arr[::2])
odd_sum = sum(arr[1::2])
if even_sum == odd_sum:
    print("Balanced")
else:
    print("Not Balanced")

#Trapping Rain Water
arr = list(map(int, input("Enter array: ").split()))
total = 0
for i in range(len(arr)):
    left = max(arr[:i+1])
    right = max(arr[i:])
    water = min(left, right) - arr[i]
    total += water
print(total)

#Subarray with Given Sum
arr = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target sum: "))
current_sum = 0
start = 0
for end in range(len(arr)):
    current_sum += arr[end]
    while current_sum > target:
        current_sum -= arr[start]
        start += 1
    if current_sum == target:
        print(f"Subarray found from index {start} to {end}")
        break
else:
    print("No subarray found with the given sum")

#Longest Subarray with Equal 0s and 1s *****
arr = list(map(int, input("Enter binary array: ").split()))
count_map = {0: -1}
count = 0
max_length = 0
for i in range(len(arr)):
    count += 1 if arr[i] == 1 else -1
    if count in count_map:
        max_length = max(max_length, i - count_map[count])
    else:
        count_map[count] = i

print(max_length)

#Merge Intervals
intervals = []
n = int(input("Enter number of intervals: "))
for _ in range(n):
    start, end = map(int, input("Enter interval (start end): ").split())
    intervals.append((start, end))
intervals.sort()
merged = [intervals[0]]
for current_start, current_end in intervals[1:]:
    last_start, last_end = merged[-1]
    if current_start <= last_end:
        merged[-1] = (last_start, max(last_end, current_end))
    else:
        merged.append((current_start, current_end))

print(merged)
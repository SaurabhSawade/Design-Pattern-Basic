# We are given an Array of Numbers. We have to find and print any Number with Maximum Frequency and Minimum Frequency.

# brute force 
# tc = n2
# sc = 1

# n = int(input())
# array = [int(input()) for _ in range(n)]

# max_frequency = 0
# max_element = array[0]
# min_frequency = 9e10
# min_element = array[0]

# # [3, 2, 3, 2, 4, 3]

# for i in range(len(array)):
#     count = 0
#     for j in range(len(array)):
#         if array[i] == array[j]:
#             count = count + 1
#     if count > max_frequency:
#                 max_frequency = count
#                 max_element = array[i]
#     elif count < min_frequency:
#                 min_frequency = count
#                 min_element = array[i]

# print(max_element,max_frequency)
#     # print(max_frequency)

# print(min_element,min_frequency)
#     # print(min_frequency)

# better apporch

n = int(input("Enter the size of the array"))
array = [int(input()) for _ in range(n)]

max_element = array[0]
max_frequency = 0
min_element = array[0]
min_frequency = 9e10

hm = {}

for i in range(len(array)):
    hm[array[i]] = hm.get(array[i],0) + 1
    max_frequency = max(max_frequency,hm[array[i]])
    min_frequency = min(min_frequency,hm[array[i]])
print(max_frequency,min_frequency)
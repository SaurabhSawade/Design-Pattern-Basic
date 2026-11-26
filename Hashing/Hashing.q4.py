# # Check if there are any two Equal numbers in an array at a distance less than or equal to k
# n = int(input())
# array = [int(input()) for _ in range(n)]
# k = int(input())

# for i in range(n):
#     for j in range(i+1,n):
#         if array[i] == array[j] and i-j < k:
#             print("yes")

def contains(nums, k):
    hm = {}
    for i, num in enumerate(nums):
        if num in hm and i - hm[num] <= k:
            return True
        hm[num] = i
    return False
 
def main():
    nums = [1, 10, 3, 1, 2, 3]
    k = 2
    if contains(nums, k):
        print("True")
    else:
        print("False")
 
if __name__ == "__main__":
    main()
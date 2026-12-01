# Given two arrays a[] and b[] -> can contain negative elements. 

# Minimize summation of a[i]*b[i] overall i -> you are allowed to re-arrange a and b in any order  

n = int(input())

a = list(map(int,input().split()))
b = list(map(int,input().split()))

a.sort()
b.sort(reverse=True)
sum = 0
for i in range(n):
    sum += a[i]*b[i]

print(sum)
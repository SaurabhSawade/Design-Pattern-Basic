n = int(input())
k = int(input())
b = list(map(int, input().split()))
 
count = 0
 
b.sort()
 
i = 0
j = 0
 
while j < n:
    d = b[j] - b[i] 
    while d > k:
        i += 1
        d = b[j] - b[i]
    count += (j - i + 1)
    j += 1
 
print(count - n)
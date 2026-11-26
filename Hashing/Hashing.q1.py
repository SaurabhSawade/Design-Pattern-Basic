n = int(input())
array = [int(input()) for _ in range(n)]

q = int(input())

for i in range(0, q):
    query = int(input())
    
    count = 0
    for j in range(0, n):
        if array[j] == query:
            count += 1
    print(count)

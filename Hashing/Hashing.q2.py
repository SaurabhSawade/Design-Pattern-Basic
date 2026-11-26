n = int(input())

array = []
hash = [0]*1000

for i in range(0,n):
    array.append(int(input()))
    hash[array[i]] = hash[array[i]] + 1

q = int(input())

for i in range(0,q):
    query = int(input())
    print(hash[query])
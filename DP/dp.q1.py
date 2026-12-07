# : We are given an array of integers(a[n]) .
#  We are given multiple queries of the form : (1, i) which means we need
#  to output the sum of all numbers from index- ‘1’ to index ‘i’ of the array.

# we can use the two for loop but the tc will be N*Q if n = 100000 = q than tle will come

n = int(input())
q = int(input())
arr = list(map(int,input().split()))
query = list(map(int,input().split()))

p = [0]*(n+1)
p[0] = arr[0]
for i in range(1,n):
    p[i] = p[i-1] + arr[i]


ans = []
for j in range(q):
    idx = query[j]
    ans.append()
print(ans)
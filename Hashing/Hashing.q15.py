n = int(input())
A = list(map(int,input().split()))
B = list(map(int,input().split()))

C = [0]*n
for i in range(n):
    C[i] = A[i]^B[i]

prefix_xor = [0]*n
prefix_xor[0] = C[0]
for i in range(n):
    prefix_xor[i] = prefix_xor[i-1]^C[i]

hm = {}

G = 0
for j in range(n):
    match = prefix_xor[j]
    if match in hm[0]:
        i = hm[match] + 1
        length = j - i + 1
        G = max(G,length)
    if match not in hm:
        hm[j] = j

print(G)

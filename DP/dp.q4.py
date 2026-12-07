n , k = map(int,input().split())
s = input().strip()

dp = [0]*n
dp[0] = 1

max_len = 1
max_idx = 0

for i in range(1,n):
    if abs(ord(s[i])- ord(s[i-1]))<= k:
        dp[i] = 1 + dp[i-1]
    else:
        dp[i] = 1

    if dp[i]>max_len:
        max_len = dp[i]
        max_idx = i

start = max_idx - max_len + 1
print(s[start:start+max_len])
    

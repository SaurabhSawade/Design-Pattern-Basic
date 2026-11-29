# Understanding :-> P1 and P2 are two players; in each player’s turn they will select the first element of the current array -> remove that element from the array -> add it to their sum; 
# -> If the latest removed element is even then we need to reverse the remaining before next player plays the game on array 

# -> Find score(P1) - score(P2) 


n = int(input())
arr = list(map(int,input().split()))

i = 0
j = n-1
flag = 1
turn = 1
first_sum = 0
second_sum = 0

while j >= i:
    if flag == 1:
        if turn == 1:
            first_sum += arr[i]
            turn = -1
        else:
            second_sum += arr[i]
            turn = 1

        if arr[i]%2 == 0:
            flag = -1
        i += 1
    else:
        if turn == 1:
            first_sum += arr[j]
            turn = -1
        else:
            second_sum += arr[j]
            turn = 1
        if arr[j]%2 == 0:
            flag = 1
        j -= 1

print(first_sum - second_sum)
# greedy algorithm to find the minimum number of notes for a given amount
N=int(input())
hun=N//100
N=N%100
fif=N//50
N=N%50
twe=N//20
N=N%20
ten=N//10
N=N%10
five=N//5
N=N%5
two=N//2
N=N%2
one=N//1
print(hun+fif+twe+ten+five+two+one)

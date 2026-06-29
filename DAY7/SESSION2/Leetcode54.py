matrix = [[1,2,3],[4,5,6],[7,8,9]]
spiral=[]
top=0
bot=len(matrix)-1
left=0
right=len(matrix[0])-1
while left<=right:
    spiral.append(matrix[top][left])
    left+=1
left=0
while top<=bot:
    spiral.append(matrix[top][right])
    top+=1
top=0
while right>=left:
    spiral.append(matrix[bot][right])
    right-=1
while bot>=top:
    spiral.append(matrix[bot][left])
print(spiral)
name=input("Enter a name:")
mid=len(name)//2
first=name[:mid]
last=name[mid:]
revFirst=first[::-1]
revLast=last[::-1]
result=revFirst+revLast
print(result)
               

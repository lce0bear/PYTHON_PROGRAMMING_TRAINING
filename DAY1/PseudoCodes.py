n=10
if n&1:
    print("odd")
else:
    print("even")

nums = [10,20,30,40,50]
print(20 in nums)
print(n is 10)
num = [10,20,30,40,50]
print(nums is num)

#swap two variables without temp and with bitwise or + or -
a= 190
b=250
a= a*b
b= a//b
a = a//b
print(a,b)

a = 20
b= 10
a = a+b
b= a-b
a = a -b 
print(a,b)

a= 10
b=15
a=a^b
b=a^b
a=a^b
print(a,b)




x=int(input())
first=x%10
while x>=10:
    x=x//10
last=x
print(first+last)

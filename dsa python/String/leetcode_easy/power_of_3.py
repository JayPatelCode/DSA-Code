n = 12

# approach 1

if n<=0:
    print(False)
    
while n%3==0:
    n//=3
    print(n)
print(n==1)
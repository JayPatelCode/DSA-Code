n = 16
# approach 1
if n<=0:
    print(False)
    
while n%4==0:
    n//=4
print(n==1)
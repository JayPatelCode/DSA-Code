n = 5
ans=[]
for i in range(1,n//2+1):
    ans.append(i)
    ans.append(-i)

if n%2==1:
    ans.append(0)
print(ans)
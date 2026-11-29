class Solution:
    def largestGoodInteger(self, num: str) -> str:
        max_dig=''
        for i in range(len(num)-2):
            if num[i]==num[i+1]and num[i+1]==num[i+2]:
                max_dig=max(num[i],max_dig)
        return max_dig*3
                


num = "42352338"       
s=Solution()
print(s.largestGoodInteger(num))
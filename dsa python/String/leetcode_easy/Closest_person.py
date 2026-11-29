class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        lst=0
        if abs(z-x)<abs(z-y):
            return 1
        elif abs(z-x)>abs(z-y):
            return 2
        else:
            return 0
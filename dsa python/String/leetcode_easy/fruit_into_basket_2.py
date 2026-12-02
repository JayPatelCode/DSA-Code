fruits = [4, 2, 5]
baskets = [3, 5, 4]

class Solution:
    def numOfUnplacedFruits(self, fruits: list[int], baskets: list[int]) -> int:
        count = 0

        for fruit in fruits:
            for i in range(len(baskets)):
                if baskets[i] >= fruit:
                    baskets[i] = 0
                    break
            else:
                count += 1

        return count


s=Solution()
print(s.numOfUnplacedFruits(fruits=fruits,baskets=baskets))
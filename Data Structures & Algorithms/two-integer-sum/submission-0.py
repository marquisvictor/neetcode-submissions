class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        empty = {}

        for j, i in enumerate(nums):
            if target-i in empty: 
                return [empty[target-i], j]
            else:
                empty[i] = j
        return []
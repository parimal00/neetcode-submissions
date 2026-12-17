class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i, n in enumerate(nums):
            check = target - n
            if hashmap.get(check) is not None:
                return [hashmap[check], i]
            
            hashmap[n] = i
        
        
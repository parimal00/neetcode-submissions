class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        hashmap = {0:1}
        pre_sum = 0
        count = 0
        for n in nums:
            pre_sum += n

            find = pre_sum - k

            if find in hashmap:
                count+=hashmap[find]
           
            hashmap[pre_sum] = hashmap.get(pre_sum, 0) + 1

        return count

        
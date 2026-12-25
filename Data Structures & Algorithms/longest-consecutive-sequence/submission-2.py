class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = set(nums)
        
        count = {}

        total_count = 0
        seen=set()
        for n in check:
            temp=n
            if n-1 in seen:
                continue
            while temp in check:
                seen.add(temp)
                total_count+=1
                temp=temp+1
            
            count[n] = total_count
            total_count = 0


        max_count = 0
        for n in count:
            if count[n] > max_count:
                max_count = count[n]

        return max_count

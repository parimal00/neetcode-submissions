class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        list1 = [1]*len(nums)
        list2 = [1] * len(nums)

        left_product =1
        for i in range(len(nums)-1):
            left_product*=nums[i]
            list1[i+1] = left_product
        
        right_product=1
        for i in range(len(nums)-1, 0, -1):
            right_product*=nums[i]
            list2[i-1] = right_product

        result = [0]*len(nums)
        for i in range(len(nums)):
            result[i]= list1[i] * list2[i]

        return result
            
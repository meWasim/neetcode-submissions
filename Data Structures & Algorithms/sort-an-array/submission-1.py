class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # if len(nums)<=1:
        #     return nums    
        # mid = nums[len(nums)//2]
        # left = [x for x in nums if x < mid] 
        # middle = [x for x in nums if x==mid]
        # right = [x for x in nums if x>mid]
        # return self.sortArray(left)+middle+self.sortArray(right)

        n = len(nums)

        for i in range(n):
            for j in range(n-i-1):
                if nums[j]>nums[j+1]:
                    nums[j],nums[j+1]=nums[j+1],nums[j]
        return nums


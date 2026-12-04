class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        # for i in range(k):
        #     temp = nums[len(nums)-1]
        #     for j in range(len(nums)-1,0,-1):
        #         nums[j]=nums[j-1]    
        #     nums[0]=temp

        # right = nums[-k:]
        # left = nums[:-k]
        # nums[:] = right + left

        # nums.reverse()
        # nums[:k] = reversed(nums[:k])
        # nums[k:] = reversed(nums[k:])

        nums[-k:]=reversed(nums[-k:])
        nums[:-k]=reversed(nums[:-k])
        nums.reverse()
        
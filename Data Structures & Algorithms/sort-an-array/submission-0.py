class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n=len(nums)
        k=0

        for i in range(n):
            for j in range(i+1,n):
                if nums[j] < nums[i]:
                    nums[i],nums[j] = nums[j],nums[i]
        return nums
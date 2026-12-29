class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        a=[]
        k=0
        for i in range(len(nums)):
            if val == nums[i]:
                continue
            a.append(nums[i])
            
        for j in range(len(a)):
            nums[j] = a[j]
        return len(a)

        
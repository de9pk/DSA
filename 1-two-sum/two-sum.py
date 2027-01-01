class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        seen={}
        r=0

        for i in range(len(nums)):
            r=target-nums[i]
            
            if r in seen:
                return [seen[r],i]
            
            seen[nums[i]]=i
            

                





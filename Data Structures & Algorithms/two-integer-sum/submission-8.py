class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(0,len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j]==target:
        #             return[i,j]

        dictt={}
        for i in range(len(nums)):
            need= target-nums[i]
            if need in dictt:
                return[dictt[need],i]
            dictt[nums[i]]=i
        return
                
        
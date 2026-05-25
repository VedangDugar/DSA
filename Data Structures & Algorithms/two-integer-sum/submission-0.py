class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        newdict = {}
        
        for i in range(len(nums)):

            complement = target - nums[i]

            if complement in newdict:
                return [newdict[complement], i]

            newdict[nums[i]] = i
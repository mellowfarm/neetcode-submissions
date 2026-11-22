class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen set for nums we have processed 
        # loop over the array and find the complement, 
        # if complement exists in the seen set
        # means we have a pair!

        seen = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            else:
                seen[num] = i
        
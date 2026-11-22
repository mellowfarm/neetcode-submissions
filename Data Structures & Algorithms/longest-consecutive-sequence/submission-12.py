class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # make nums a set & elem -1 not in the set O(1), if yes -> start of a sequence
        # while nums[i] + 1 in nums, increment curr seq length then compare w 
        # global max

        nums = set(nums) # remove duplicates
        longest = 0 # global max length 
        
        for num in nums:
            if num-1 not in nums: # start of sequence 
                curr_num = num
                while curr_num + 1 in nums:
                    curr_num += 1
                longest = max(longest, curr_num-num+1)
        
        return longest



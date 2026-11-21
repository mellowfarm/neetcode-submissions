class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # state: dp[i] = length of longest increasing subsequence ending at nums[i]
        # recurrence: dp[i] = max(dp[j]) + 1 where nums[j] < nums[i] and j < i
        # base: dp[0] = 1
        # answer: max(dp)

        dp = [0] * (len(nums))
        dp[0] = 1
        for i in range(1, len(nums)):
            curr_max = 0
            for j in range(i):
                if nums[j] < nums[i]:
                    curr_max = max(curr_max, dp[j])
            dp[i] = curr_max + 1
        
        return max(dp)
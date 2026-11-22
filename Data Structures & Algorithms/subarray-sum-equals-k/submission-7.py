class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # prefix sum array = ps
        # for each pos in prefix sum, check if its = target or it - anything before
        # it = target

        ps = 0
        seen = {}
        subarrays = 0
        for i, num in enumerate(nums):
            ps += num
            complement = ps - k
            if complement == 0:
                subarrays += 1
            if complement in seen:
                subarrays += seen[complement]
            seen[ps] = seen.get(ps, 0) + 1
        
        return subarrays

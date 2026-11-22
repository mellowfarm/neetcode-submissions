class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # prefix sum array = ps
        # for each pos in prefix sum, check if its = target or it - anything before
        # it = target

        curr_sum = 0
        seen = defaultdict(list)
        ps = []
        subarrays = 0
        for i, num in enumerate(nums):
            curr_sum += num
            ps.append(curr_sum)
            complement = ps[i] - k
            if complement == 0:
                subarrays += 1
            if complement in seen:
                subarrays += len(seen[complement])
            seen[ps[i]].append(i)
        
        return subarrays

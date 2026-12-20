class Solution:
    def rob(self, nums: List[int]) -> int:
        rob_next2 = 0  # dp[i + 2]
        rob_next1 = 0  # dp[i + 1]

        for value in reversed(nums):
            current = max(rob_next1, value + rob_next2)
            rob_next2 = rob_next1
            rob_next1 = current

        return rob_next1
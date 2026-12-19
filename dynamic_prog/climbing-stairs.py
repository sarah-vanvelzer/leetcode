# Pattern: build up via prev1 & prev2
#   on ith: n(i-1) + n(i-2) (updated prev1 = prev1 + prev2)
#   on (i-1)th: n(i-1) (updated prev2 = prev1)
# Time: O(n)
# Space: O(1)
# Mistakes: understanding prev increments & starting values
# Revisit: yes

class Solution:
    def climbStairs(self, n: int) -> int:
        # Inputs: number of steps to top
        # Outputs: number of different ways to get to top via 1 or 2 steps

        # Strategy: number ways to get to step n is number of ways to get to step (n-1) +
        #   number of ways to get to step (n-2)

        if n <= 2:
            return n

        prev1 = 2
        prev2 = 1
        
        for _ in range(3, n+1):
            new = prev1 + prev2
            prev2 = prev1
            prev1 = new
        
        return prev1
            
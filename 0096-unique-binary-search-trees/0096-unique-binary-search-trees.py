class Solution:
    def numTrees(self, n: int) -> int:
        # dp[i] stores the number of unique BSTs with i nodes
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        # Compute number of unique BSTs for each size from 2 to n
        for nodes in range(2, n + 1):
            for root in range(1, nodes + 1):
                left = dp[root - 1]
                right = dp[nodes - root]
                dp[nodes] += left * right

        return dp[n]
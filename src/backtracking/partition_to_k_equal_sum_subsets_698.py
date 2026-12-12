class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        if total % k:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        n = len(nums)
        visited = [False] * n

        def backtrack(start: int, cur: int, left: int) -> bool:
            if left == 1:  # remainder must sum to target
                return True
            if cur == target:
                return backtrack(0, 0, left - 1)

            for i in range(start, n):
                if visited[i] or cur + nums[i] > target:
                    continue
                # duplicate pruning: same value as a previous unused element
                if i > 0 and nums[i] == nums[i - 1] and not visited[i - 1]:
                    continue
                visited[i] = True
                if backtrack(i + 1, cur + nums[i], left):
                    return True
                visited[i] = False
                if cur == 0:  # first item of an empty bucket failed
                    return False
            return False

        return backtrack(0, 0, k)

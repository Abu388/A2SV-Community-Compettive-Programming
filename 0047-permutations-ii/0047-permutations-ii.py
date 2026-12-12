class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        used = [False] * len(nums)

        def backtrack(arr):
            if len(arr) == len(nums):
                res.append(arr.copy())
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                # skip duplicates
                if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                    continue

                used[i] = True
                arr.append(nums[i])
                backtrack(arr)
                arr.pop()
                used[i] = False

        backtrack([])
        return res

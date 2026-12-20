class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        n = len(nums)

        for i in range(n):
            smallest = nums[i]
            largest = nums[i]

            for j in range(i, n):
                smallest = min(smallest, nums[j])
                largest = max(largest, nums[j])

                total += largest - smallest

        return total
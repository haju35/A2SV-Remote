
class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        """
        Do not return anything.
        Modify nums in-place instead.
        """

        sorted_nums = sorted(nums)

        n = len(nums)
        mid = (n + 1) // 2

        small = mid - 1
        large = n - 1

        for i in range(n):
            if i % 2 == 0:
                nums[i] = sorted_nums[small]
                small -= 1
            else:
                nums[i] = sorted_nums[large]
                large -= 1

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        data_cheked = set()
        for i in range(len(nums)):
            if nums[i] in data_cheked:
                return True
            data_cheked.add(nums[i])

        return False
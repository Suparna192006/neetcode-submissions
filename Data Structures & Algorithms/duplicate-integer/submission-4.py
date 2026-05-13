class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length_list = len(nums)
        length_set = len(set(nums))
        if length_list == length_set:
            return False
        else:
            return True

#12/26/26
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hist = set()
        for num in nums:
            if num in hist:
                return True
            hist.add(num)
        return False
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # have a hashset that stores values from the array
        # # if the hashset has the value in the array taht emans tis a dupe

        dupe = set()

        for i in range(len(nums)):
            if (nums[i] in dupe):
                return True
            dupe.add(nums[i])
        return False
        
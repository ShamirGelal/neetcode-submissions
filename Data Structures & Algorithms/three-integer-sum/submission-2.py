class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = [
            
        ]
        # loop 
        for i in range(len(nums)):
            if (i > 0 and nums[i] == nums[i - 1]):
                continue
            left = i + 1
            right = len(nums) - 1
            while (left < right):
                if (nums[i] + nums[left] + nums[right] == 0):
                    output.append([nums[i], nums[left], nums[right]])

                    left = left + 1
                    right = right - 1

                    while (nums[left] == nums[left - 1] and left < right):
                        left = left + 1
                    while (nums[right] == nums[right + 1] and left < right):
                        right = right - 1


                elif (nums[i] + nums[left] + nums[right] < 0):
                    left = left + 1
                else:
                    right = right - 1
        return output

        
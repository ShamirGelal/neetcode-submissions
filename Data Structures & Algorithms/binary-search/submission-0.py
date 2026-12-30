class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while (left <= right):
        
            #calulate the middle index
            middle = (left + right) // 2
            
            #If I find the target value, return it
            if (nums[middle] == target):
                return middle

            # if the middle is less than the target change left
            if (nums[middle] < target):
                left = middle + 1
            
            # if middle is bigger than target change right
            if (nums[middle] > target):
                right = middle - 1
        return -1
        
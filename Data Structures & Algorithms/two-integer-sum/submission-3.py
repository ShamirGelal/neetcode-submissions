class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # store values from nums into a hashamp key is the value value is the index
        #if the target - nums[i] is in the hashmap then return nums[i] and that value
        seen ={}
        
        # Stores the indexes
        arr = []

        # loop through the array

        for i in range(len(nums)):

            # target - nums[i] is needed value to make nums[i] + x = target
            # check if x exists in the seen hashmap. if it does return 
            if target - nums[i] in seen:
                arr.append(seen.get(target - nums[i]))
                arr.append(i)
            else:
                seen[nums[i]] = i
        
        return arr
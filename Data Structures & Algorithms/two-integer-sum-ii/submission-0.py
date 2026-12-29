class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        arr = []
        while left < right:
            if (numbers[left] + numbers[right] == target):
                arr.append(left + 1)
                arr.append(right + 1)
                break
            if (numbers[left] + numbers[right] > target):
                right = right - 1
            if (numbers[left] + numbers[right] < target):
                left = left + 1
        return arr
        
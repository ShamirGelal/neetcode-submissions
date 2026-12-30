class MinStack:

    def __init__(self):
        self.nums = []
        self.minNums = []
    def push(self, val: int) -> None:
        self.nums.append(val)
        if self.minNums:
            val = min(val, self.minNums[-1])
        self.minNums.append(val)

    def pop(self) -> None:
        self.nums.pop()
        self.minNums.pop()

    def top(self) -> int:
        return self.nums[len(self.nums) - 1]

    def getMin(self) -> int:
        return self.minNums[-1]

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix) - 1
        while (top <= bottom):
            middle = (top + bottom) // 2
            firstMiddleElement = matrix[middle][0]
            lastMiddleElement = matrix[middle][len(matrix[middle])-1]
            if (target >= firstMiddleElement and target <= lastMiddleElement):
                #binary search this row
                left = 0
                right = len(matrix[middle]) - 1

                while (left <= right):
                    mid = (left + right) // 2
                    if (matrix[middle][mid] == target):
                        return True
                    
                    if (matrix[middle][mid] < target):
                        left = mid + 1
                    
                    if (matrix[middle][mid] > target):
                        right = mid - 1
                return False
            if (target < firstMiddleElement):
                #check top -> middle - 1
                bottom = middle - 1
            if (target > lastMiddleElement):
                #middle + 1 -> bottom
                top = middle + 1
            # get the first element on the middle
            # get the last element on the middle
            # if target is inbetween top and middle then I know I have to cut in half from top -> middle
            # if target is inbetween middle first element and middle last element I can now just check that row
            # if target is inbetween middle last element and bottom first element then I can cut in half from middle -> bottom 
        return False
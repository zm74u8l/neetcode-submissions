class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #binary search each line 
        low, high= 0, len(matrix) - 1 

        while low <= high:
            mid = low + (high - low)//2
            if target > matrix[mid][-1]:
                low = mid + 1
            elif target < matrix[mid][0]:
                high = mid - 1 
            else:
                # target >= matrix[mid][0] and target <= matrix[mid][-1]:

                low1, high1= 0, len(matrix[mid]) - 1 
                

                while low1 <= high1:
                    mid1 = low1 + (high1 - low1)//2
                    if target > matrix[mid][mid1]:
                        low1 = mid1 + 1
                    elif target < matrix[mid][mid1]:
                        high1 = mid1 - 1
                    else:
                        return True 

                return False

        return False


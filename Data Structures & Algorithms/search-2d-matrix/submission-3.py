class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        n , m = len(matrix) , len(matrix[0])

        i = 0

        while i < n:

            low = 0 
            high = m-1

            while low <= high:
                mid = (low + high) // 2
                if matrix[i][mid] == target:
                    return True
                elif target < matrix[i][mid]:
                    high = mid-1
                else:
                    low = mid+1
        
            i = i +1
        
        return False
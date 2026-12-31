from typing import List

class Solution:
    """ Function to count reverse
    pairs where a[i] > 2 * a[j]"""
    def reversePairs(self, nums: List[int]) -> int:
        
        # Call countPairs with the list and its length
        return self.countPairs(nums, len(nums))
    
    """ Helper function to count pairs
    satisfying the condition a[i] > 2 * a[j]"""
    def countPairs(self, nums: List[int], n: int) -> int:
        
        # Initialize count of reverse pairs
        cnt = 0
        
        """ Nested loops to check each
        pair (i, j) where i < j"""
        for i in range(n):
            for j in range(i + 1, n):
                
                """ Check if the condition 
                a[i] > 2 * a[j] holds"""
                if nums[i] > 2 * nums[j]:
                    
                    """ Increment count if
                    condition is satisfied"""
                    cnt += 1
                    
        # Return the total count of reverse pairs
        return cnt

if __name__ == "__main__":
    nums = [6, 4, 1, 2, 7]
    
    # Create an instance of the Solution class
    sol = Solution()
    
    cnt = sol.reversePairs(nums)
    
    # Output the result
    print("The number of reverse pairs is:", cnt)

# https://app.notion.com/p/Brute-447f79cdb3f980d286f9ce7773c3c060
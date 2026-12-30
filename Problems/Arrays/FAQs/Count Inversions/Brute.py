from typing import List

class Solution:
    # Function to find number of inversions in an array
     def numberOfInversions(self, nums: List[int]) -> int:
        
        # Size of the array
        n = len(nums)

        # Count the number of pairs
        cnt = 0

        for i in range(n):
            for j in range(i + 1, n):
                
                """ If nums[i] is greater than 
                nums[j], increase count by 1"""
                if nums[i] > nums[j]:
                    cnt += 1

        # Return the count of inversions
        return cnt

# Main function
if __name__ == "__main__":
    nums = [5, 4, 3, 2, 1]
    
    # Create an instance of Solution class
    sol = Solution()

    result = sol.numberOfInversions(nums)
    
    # Print the number of inversions found
    print(f"The number of inversions is: {result}")
# https://app.notion.com/p/Brute-446f79cdb3f98035919df433d4b67ebf
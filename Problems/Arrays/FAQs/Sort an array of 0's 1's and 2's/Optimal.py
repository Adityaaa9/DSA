from typing import List
class Solution:
    # Function to sort the array containing only 0s, 1s, and 2s
    def sortZeroOneTwo(self, nums):
        # 3 pointers: low, mid, high
        low, mid, high = 0, 0, len(nums) - 1
        
        while mid <= high:
            if nums[mid] == 0:
                
                """ Swap nums[low] and nums[mid], then
                move both low and mid pointers forward"""
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
                
            elif nums[mid] == 1:
                
                # Move mid pointer forward
                mid += 1
                
            else:
                
                """ Swap nums[mid] and nums[high], 
                then move high pointer backward"""
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

# Main function for testing
if __name__ == "__main__":
    nums = [0, 2, 1, 2, 0, 1]
    
    # Create an instance of Solution class
    sol = Solution()

    sol.sortZeroOneTwo(nums)
    
    # Print the array elements after sorting
    print("After sorting:")
    print(nums)


# https://app.notion.com/p/Optimal-42cf79cdb3f9801fb485f504bfb22665
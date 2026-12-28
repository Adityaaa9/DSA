class Solution:
    # Function to find repeating and missing numbers
    def findMissingRepeatingNumbers(self, nums):
        
        # Size of the array
        n = len(nums)
        repeating, missing = -1, -1

        # Find the repeating and missing number:
        for i in range(1, n + 1):
            
            # Count the occurrences:
            cnt = 0
            
            for j in range(n):
                if nums[j] == i:
                    cnt += 1

            # Check if i is repeating or missing
            if cnt == 2:
                repeating = i
            elif cnt == 0:
                missing = i

            # If both repeating and missing
            # are found, break out of loop
            if repeating != -1 and missing != -1:
                break
        
        # Return [repeating, missing]
        return [repeating, missing]


if __name__ == "__main__":
    nums = [3, 1, 2, 5, 4, 6, 7, 5]
    
    # Create an instance of Solution class
    sol = Solution()

    result = sol.findMissingRepeatingNumbers(nums)
    
    # Print the repeating and missing numbers found
    print(f"The repeating and missing numbers are: {{{result[0]}, {result[1]}}}")

# https://app.notion.com/p/Brute-444f79cdb3f9803abee3d3ff9334ddcf
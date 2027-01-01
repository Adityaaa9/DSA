class Solution:
    # Function to find the maximum product subarray
    def maxProduct(self, nums):
        # Initialize result to minimum possible integer
        result = float('-inf')

        # Iterate through all subarrays
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                prod = 1

                # Calculate product of subarray 
                for k in range(i, j + 1):
                    prod *= nums[k]

                # Update result with the maximum product found
                result = max(result, prod)

        # Return the maximum product found
        return result

if __name__ == "__main__":
    nums = [4, 5, 3, 7, 1, 2]
    
    # Create an instance of the Solution class
    sol = Solution()
    
    maxProd = sol.maxProduct(nums)

    # Print the result
    print("The maximum product subarray:", maxProd)
# https://app.notion.com/p/Brute-448f79cdb3f98066856fe1a3df8fbd96
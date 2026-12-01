from typing import List

class Solution:
    #function to find quadruplets having sum equal to target
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        #size of array
        n = len(nums)
        
        #Set to store unique quadruplets
        ans = set()
        
        # Checking all possible quadruplets
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for l in range(k + 1, n):
                        # Calculate the sum of the current quadruplet
                        sum_val = nums[i] + nums[j] + nums[k] + nums[l]
                        
                        # Check if the sum matches the target
                        if sum_val == target:
                            temp = [nums[i], nums[j], nums[k], nums[l]]
                            # Sort the quadruplet to ensure uniqueness
                            temp.sort()
                            ans.add(tuple(temp))
        
        return list(ans)

if __name__ == "__main__":
    nums = [4, 3, 3, 4, 4, 2, 1, 2, 1, 1]
    target = 9
    
    #Create an instance of Solution class
    sol = Solution()
    
    ans = sol.fourSum(nums, target)
    
    # Print the result
    print("The quadruplets are: ")
    for quad in ans:
        print(f"[{', '.join(map(str, quad))}]")


# https://app.notion.com/p/Brute-429f79cdb3f98010ad35e432db81ddbb
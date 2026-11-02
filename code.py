# class Solution:
#     def minMoves(self, nums):
#         maxi = max(nums)
#         c = 0
#         n=len(nums)
#         i=0
#         while len(set(nums))!=1:
#             if nums[i]==maxi:
#                 continue
#             if maxi<max(nums):
#                 maxi=max(nums)
#             nums[i]= nums[i]+1
#             c+=1
#             i+=1
#             if i==n:
#                 i=0
#             if len(set(nums))==1:
#                 break
        
#         return c

# nums = [1,1,1000000000]
# print(Solution().minMoves(nums))
from collections import Counter
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        dic=Counter(nums)
        ans=0

        for i in dic:
            if dic[i]==1:
                ans=i
                break
        return ans
        
        

        
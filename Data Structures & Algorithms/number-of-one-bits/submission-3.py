class Solution:
    def hammingWeight(self, n: int) -> int:
        # return len([_ for _ in str(bin(n)) if _ =='1'])
        count=0

        for i in range(32):
            if n&1==1:
                count+=1
            n=n>>1
        return count

        
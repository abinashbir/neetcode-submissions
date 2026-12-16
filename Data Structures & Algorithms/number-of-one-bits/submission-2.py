class Solution:
    def hammingWeight(self, n: int) -> int:
        return len([_ for _ in str(bin(n)) if _ =='1'])

        
class Solution:
    def fib(self, n: int) -> int:
        if n==0:
            return 0
        if n==1:
            return 1
        last=self.fib(n-1)
        secondlast=self.fib(n-2)
        ans=last+secondlast
        return ans
        
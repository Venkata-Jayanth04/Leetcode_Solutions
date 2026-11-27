class Solution:
    def num(self, n):
        if n == 0:
            return 0
        
        if n == 1:
            return 1

        res = self.num(n-1) + self.num(n-2)

        return res

    def fib(self, n: int) -> int:

        return self.num(n)
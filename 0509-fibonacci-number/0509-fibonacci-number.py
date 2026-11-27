class Solution:
    def fib(self, n: int) -> int:
        t0 = 0
        t1 = 1

        if n == 0:
            return t0
        
        if n == 1:
            return t1

        for i in range(2,n+1):
            t2 = t0 + t1
            t0 = t1
            t1 = t2
        
        return t2
class Solution:
    def recurse(self, s: str, l: int, r: int):
        res = []
        if l > 0:
            res += self.recurse(s+"(",l-1,r)
        if r>l:
            res += self.recurse(s+")",l,r-1)
        if r==0 and l==0:
            return [s]
        return res
        

    def generateParenthesis(self, n):
        return self.recurse("",n,n)
    
        
solver = Solution()

print(solver.generateParenthesis(1))
print(solver.generateParenthesis(2))
print(solver.generateParenthesis(3))
print(solver.generateParenthesis(4))
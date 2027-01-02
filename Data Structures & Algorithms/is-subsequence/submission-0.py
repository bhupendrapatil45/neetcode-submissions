class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        def silver(A,B):
            if A ==len(s):
                return True
            if B ==len(t):
                return False
            
            if s[A] == t[B]:
                return silver(A+1, B+1)
            return silver(A, B+1)
        return silver(0,0)

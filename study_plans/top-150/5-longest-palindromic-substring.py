class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        if len(s) == 1:
            return s
        
        pal = s[0]
        for i in range(0,len(s)):
            even_pal = ""
            if i < len(s)-2 and s[i] == s[i+2]:
                left,right = i,i+2
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    evn_pal = s[left:right+1]
                    left,right = left-1, right+1
                if len(evn_pal) > len(pal):
                    pal = evn_pal
            if i < len(s)-1 and s[i] == s[i+1]:
                left,right = i,i+1
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    evn_pal = s[left:right+1]
                    left,right = left-1, right+1
                if len(evn_pal) > len(pal):
                    pal = evn_pal
            else:
                continue
            
            
        return pal
            
        
assert(Solution().longestPalindrome("cccc") == "cccc")
# single pointer
# 2 cases: one is a palindrome with odd len characters and middle character can be anything
# other case is even len characters and no middle character 
# iterate through s and check if in either case

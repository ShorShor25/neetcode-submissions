class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
        return res
'''
str = 'abcdabcbc'
charSet = []

l | r | res |set
0 | 0 |  0  | a
0 | 1 |  2  | a,b
0 | 2 |  3  | a,b,c
0 | 3 |  4  | a,b,c,d
1 | 4 |  4  | b,c,d,a
2 | 5 |  4  | c,d,a,b



'''
        
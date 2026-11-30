class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0

        l = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)

            while (r - l + 1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res

'''
s = 'AAABABB', k = 1

count = {
    A : 3
    B : 3
}

l | r | res
-----------
0 | 0 | 1
0 | 1 | 2
0 | 2 | 3
0 | 3 | 4
0 | 4 | 5
0->1| 5 | 5
1->2 | 6 | 5
'''
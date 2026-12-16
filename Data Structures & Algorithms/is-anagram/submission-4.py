class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        re = {}
        for i in range(0,len(s)):
            if s[i] not in re:
                re[s[i]] = 1
            else:
                re[s[i]] += 1
            if t[i] not in re:
                re[t[i]] = -1
            else:
                re[t[i]] -= 1
        for i in re.values():
            if i != 0:
                return False
        return True 
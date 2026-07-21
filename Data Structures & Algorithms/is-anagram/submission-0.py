class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        KataS,KataT={},{}
        for kata in range(len(s)):
            KataS[s[kata]]=1+KataS.get(s[kata],0)
            KataT[t[kata]]=1+KataT.get(t[kata],0)
        for i in KataS:
            if KataS[i]!= KataT.get(i,0):
                return False
        return True

        
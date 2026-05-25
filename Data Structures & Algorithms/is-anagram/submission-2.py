class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if (len(s) != len(t)):
            return False

        newdict1 = {}
        newdict2 = {}

        for i in s:
            newdict1[i] = newdict1.get(i, 0) + 1

        for j in t:
            newdict2[j] = newdict2.get(j,0) + 1

        return newdict1 == newdict2

        
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        grps = defaultdict(list)

        for word in strs:

            key = ''.join(sorted(word))

            grps[key].append(word)

        return list(grps.values())
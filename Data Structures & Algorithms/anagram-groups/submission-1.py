class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = {}
        for st in strs:
            sst = "".join(sorted(st))
            if sst not in grp.keys():
                grp[sst] = []
            grp[sst].append(st)
        return list(grp.values())
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        longest_common = ""
        if not strs:
            return ""
        for i in range(len(strs[0])):
            if all(len(word)>i and word[i]==strs[0][i] for word in strs):
                longest_common+=strs[0][i]
            else:
                break
        return longest_common
        
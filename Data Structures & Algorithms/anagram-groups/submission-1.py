from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        letter_to_words=defaultdict(list)
        for word in strs:
            letter_to_words[tuple(sorted(word))].append(word)

        return list(letter_to_words.values())


        
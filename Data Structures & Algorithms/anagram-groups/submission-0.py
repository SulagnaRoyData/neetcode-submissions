class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_table={}
        for i in strs:
            sorted_string = ''.join(sorted(i))
            if sorted_string not in str_table:
                str_table[sorted_string]=[]
            str_table[sorted_string].append(i)
       
        return list(str_table.values())


        
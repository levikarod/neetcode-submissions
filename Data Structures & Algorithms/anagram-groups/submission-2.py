class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        array = []
        map = {}
        for string in strs:
            srtd = ''.join(sorted(string))
            index = map.get(srtd, False)
            if index == False:
                array.append([])
                map[srtd] = len(array)
            array[index-1].append(string)
        return array

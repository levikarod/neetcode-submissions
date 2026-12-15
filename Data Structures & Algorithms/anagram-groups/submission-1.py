class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ["act","pots","tops","cat","stop","hat"]
        # counting
        # sorting
        # same number of letters
        # same characters

        # go through each one and check if we have seen this before and store it with seen.
        # store seens together
        # dynamically create arrays for each of the ones we have seen.
        # hash map to count and check against.

        # {
        #     "act": []
        # }
        
        # {
        #     "act": 0
        # }

        # [["act"]]

        # looping through items, when a new item sorted is equal to "act", append on it

        # then have a array of all the values in the dict.


        # ------
        # istead of having a key of the anagram sorted, have a index of the array within the array.
        array = []
        map = {}
        for string in strs:
            srtd = str(sorted(string))
            index = map.get(srtd, False)
            if index == False:
                array.append([])
                map[srtd] = len(array)
            array[index-1].append(string)
        return array

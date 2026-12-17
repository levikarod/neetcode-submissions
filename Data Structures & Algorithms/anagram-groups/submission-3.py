class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # going to loop through all items.
        # store seen chars in an array
        # dynamic where we can create keys for each new combination
        # dictionary 
        # Sort them
        # append them to the array in the dict value
        # .values()

        mapped = defaultdict(list)

        for word in strs:
            sword = ''.join(sorted(word))
            mapped[sword].append(word)
        
        return list(mapped.values())
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Option 1
        # [1,2,4,2,3,1,3,3]
        # Count all numbers n
        # Sort them by highest frequency m
        # returning the first k numbers, use a set? o 1

        
        count = defaultdict(int)
        freq = [[] for i in range(0,len(nums))]
        for n in nums:
            count[n] += 1

        for n,c in count.items():
            freq[c-1].append(n)

        result = []
        for bi in range(len(freq), 0, -1):
            b = freq[bi-1]
            for n in b:
                result.append(n)
                if len(result) == k:
                    return result
        return []


        

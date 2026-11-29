class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # make occurences map
        # add values to frequency bucket array of length len(nums)
        # loop backwards through to construct result

        numToFreq = defaultdict(int)
        for num in nums:
            numToFreq[num] += 1

        frequencyLists = [ [] for _ in range(len(nums))]

        for num, freq in  numToFreq.items():
            frequencyLists[freq-1].append(num)

        result = []
        for freqList in reversed(frequencyLists):
            #can be this simple because unique answer guarantee
            if len(result) < k:
                result += freqList 

        return result

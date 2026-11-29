class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int: #(n+1)(maxCycles - 1) + numMax -> lower bound

        cycleCounts = [0] * 26
        for task in tasks:
            cycleCounts[ord(task) - ord('A')] += 1

        maxCycles = max(cycleCounts)
        numMax = 0

        for cycle in cycleCounts:
            if cycle == maxCycles:
                numMax += 1


        return max((n+1)*(maxCycles - 1) + numMax, len(tasks))
        
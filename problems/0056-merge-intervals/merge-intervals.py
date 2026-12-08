class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x: x[0])
        # intervals.sort(key = lambda x: (x[0], -x[1]))
        result = [intervals[0]]

        def merge(item1, item2):
            if item2[0] <= item1[1]:
                result[-1] = [item1[0], max(item1[1], item2[1])]
            else:
                result.append(item2)
            
        for i in range(1, len(intervals)):
            merge(result[-1], intervals[i])

        return result
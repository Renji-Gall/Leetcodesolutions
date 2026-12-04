class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda i : i[0])

        outputs = [intervals[0]]

        for start, end in intervals[1:]:
            if start <= outputs[-1][1]:
                outputs[-1][1] = max(outputs[-1][1], end)
            else:
                outputs.append([start, end])
        return outputs
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        count = 0
        res = [intervals[0]]
        for (s, e) in intervals[1:]:
            if s < res[-1][1]:
                res[-1][1] = min(res[-1][1], e)
                count+= 1
            else:
                res.append([s,e])
        return count



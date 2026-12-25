class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        '''
            add to solution list
            sort first

            if list empty -> add interval
            else:
                if last intervals endtime is >= next intervals start time (overlap):
                    replace last intervals endtime with max(endtime new, endtime old)
                else:
                    add to list
            return list
        '''
        sol = []
        intervals.sort()
        for start, end in intervals:
            if len(sol) == 0:
                sol.append([start,end])
            else:
                if sol[-1][1] >= start:
                    sol[-1][1] = max(sol[-1][1], end)
                else:
                    sol.append([start,end])
        return sol
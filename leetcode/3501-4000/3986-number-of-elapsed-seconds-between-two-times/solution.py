class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def to_sec(t):
            h, m, s = map(int, t.split(':'))
            return h * 3600 + m * 60 + s

        return to_sec(endTime) - to_sec(startTime)

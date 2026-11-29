class Solution:
    def recoverOrder(self, order, friends):
        fs = set(friends)
        return [x for x in order if x in fs]

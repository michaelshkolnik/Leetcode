# Given an array of integers citations where citations[i] is the number 
# of citations a researcher received for their ith paper, return the researcher's h-index.
#
# The h-index is defined as the maximum value of h such that 
# the given researcher has published at least h papers that have each been cited at least h times.
#



class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        # idea is we track how many papers with [index] or above citations have been written
        # for the given example it would be 0:5, 1:4, 2:3, 3:3, 4:2, 5:2, 6:2
        # then we can look for the highest index where its key is >= to it, which in our case is 3

        # for the second example, we'd get 1: 3, 2: 1, 3: 1, and thus return 1

        n = len(citations)
        buckets = [0] * (n + 1)

        for c in citations:
            if c >= n:
                buckets[n] += 1
            else:
                buckets[c] += 1

        papers = 0
        for h in range(n, -1, -1):
            papers += buckets[h]
            if papers >= h:
                return h

        return 0
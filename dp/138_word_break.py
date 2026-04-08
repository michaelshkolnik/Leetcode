# Given a string s and a dictionary of strings wordDict, return true if s
# can be segmented into a space-separated sequence of one or more dictionary words.
# Note that the same word in the dictionary may be reused multiple times in the segmentation.
#
#

# Solution: we can use DP to keep track of whether we can solve the problem at index i
# and use that to construct a full solution

class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: bool
        """
        
        # set up array where d[i] is a boolean representing whether we can reach this element using dict words 
        # d[0] is always True as we can just do nothing
        # if d[-1] is True then we can do the whole string
        wordSet = set(wordDict)
        d = [False] * (len(s) + 1)
        d[0] = True
        for i in range(len(s)):
            for j in range(i, len(s)):
                if d[i] and s[i:j + 1] in wordSet:
                    d[j + 1] = True
        
        return d[-1] 
        
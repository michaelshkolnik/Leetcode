# You are given an array arr of size n consisting of non-empty strings.
# Find a string array answer of size n such that:
# answer[i] is the shortest substring of arr[i] that does not occur as a substring in any other string in arr. 
# If multiple such substrings exist, answer[i] should be the lexicographically smallest. 
# And if no such substring exists, answer[i] should be an empty string.
# Return the array answer.

class Solution(object):
    def shortestSubstrings(self, arr):
        """
        :type arr: List[str]
        :rtype: List[str]
        """
        # Maps substring -> number of different strings in arr that contain it
        freq = {}

        # Store the unique substrings for each string so we don't regenerate them later
        all_subs = []

        # Step 1: For each string, generate ALL DISTINCT substrings
        for s in arr:
            seen = set()

            # Generate every substring s[i:j+1]
            for i in range(len(s)):
                for j in range(i, len(s)):
                    seen.add(s[i:j + 1])

            all_subs.append(seen)

            # Count this substring once for THIS string
            for sub in seen:
                freq[sub] = freq.get(sub, 0) + 1

        # Step 2: For each string, find the shortest substring
        # that appears only in this string
        ans = []

        for seen in all_subs:
            best = ""

            for sub in seen:
                # Valid only if this substring appears in exactly one string total
                if freq[sub] == 1:
                    # First valid candidate
                    if best == "":
                        best = sub
                    # Prefer shorter substring
                    elif len(sub) < len(best):
                        best = sub
                    # If same length, prefer lexicographically smaller
                    elif len(sub) == len(best) and sub < best:
                        best = sub

            ans.append(best)

        return ans
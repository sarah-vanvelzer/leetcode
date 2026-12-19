# Pattern: use sliding window + calculate max letter freq (subtract k to sum)
# Time: O(n)
# Space: O(1) (counter holds distinct counts so at most 26)
# Revisit: no

from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Inputs: string & integer k indicating most letters than can be changed
        # Outputs: longest substring of repeated characters (up to k letter switches)

        left = 0
        chars = Counter() # store letter counts
        max_freq = 0
        best = 0
        
        for right in range(len(s)):
            chars[s[right]] += 1
    
            # Update max_freq (only one count changed)
            max_freq = max(max_freq, chars[s[right]])

            # If more than k mistmaches, increment left ptr (& remove counts)
            while (right - left + 1 - max_freq > k):
                chars[s[left]] -= 1
                left += 1

            # Recalculate best
            best = max(best, right - left + 1)

        return best
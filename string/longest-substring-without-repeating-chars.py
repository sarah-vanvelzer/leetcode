# Pattern: use sliding window + set containing all characters in window
# Time: O(n)
# Space: O(n)
# Mistakes: intuition + ensuring characters not front/end are accounted for
# Revisit: yes

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Inputs: string
        # Outputs: longest subtring without duplicate characters
        
        left = 0
        seen = set()
        best = 0

        for right in range(len(s)):
            # While in set, increase left index & remove char from set
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            # Add the right character
            seen.add(s[right])
            best = max(best, right - left + 1)

        return best
# Pattern: grow window until all freq's, then subtract from left while still valid
#   use matches & required to track frequency matches (per-character basis)
# Time: O(n + m)
# Space: O(1)
# Mistakes: general intuition + using matches & required (vs. rechecking all chars)
# Revisit: yes

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Inputs: string s & t
        # Outputs: smallest window in s such that every char in t is included

        # Populate t frequency map
        need = {}
        for c in t:
            need[c] = need.get(c, 0) + 1
        
        have = {}
        left = 0
        min_wind = ""
        min_length = float("inf")

        matches = 0
        required = len(need)

        for right in range(len(s)):
            c = s[right]
            have[c] = have.get(c, 0) + 1

            if c in need and have[c] == need[c]:
                matches += 1
            
            while matches == required:
                if min_length > right - left + 1:
                    min_wind = s[left : right + 1]
                    min_length = right - left + 1

                # Remove leftmost char from have hashmap
                left_char = s[left]
                have[s[left]] = have.get(s[left], 0) - 1
                left += 1

                # Recheck validity
                if left_char in need and have[left_char] < need[left_char]:
                    matches -= 1
        
        return min_wind


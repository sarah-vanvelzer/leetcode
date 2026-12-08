# Pattern: increase count every time remainder is 1
# Time: O(logn)
# Space: O(1)
# Revisit: yes

class Solution:
    def hammingWeight(self, n: int) -> int:
        # Inputs: integer
        # Ouputs: number of 1s in binary representation

        # Divide by 2 & take the remainder (then read upside down)
        #   to convert to binary

        bit_count = 0

        while n >= 1:
            if n % 2 == 1:
                bit_count += 1
            n = n // 2
        
        return bit_count
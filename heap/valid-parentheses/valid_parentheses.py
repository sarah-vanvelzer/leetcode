# Pattern: push opening parentheses onto stack, pop when find counterpart
# Time: O(n)
# Space: O(n)
# Mistakes: incorrect T/F check at end + testing with list instead of str
# Revisit: no

class Solution:
    def isValid(self, s: str) -> bool:
        # Inputs: string of parentheses characters
        # Outputs: True if valid & False otherwise

        stack = []

        for i in range(len(s)):
            # push opening parentheses to the stack
            if s[i] == '(' or s[i] == '{' or s[i] == '[':
                stack.append(s[i])
            else: # closing parentheses
                if not stack:
                    return False
                
                top_stack = stack.pop()
                if s[i] == ")" and top_stack != "(":
                    return False
                elif s[i] == "}" and top_stack != "{":
                    return False
                elif s[i] == "]" and top_stack != "[":
                    return False

        # confirm stack empty
        if stack:
            return False
        
        return True
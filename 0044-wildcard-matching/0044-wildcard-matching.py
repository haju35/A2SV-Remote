
class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        i = 0
        j = 0

        star = -1
        match = 0

        while i < len(s):

            # Characters match or pattern has '?'
            if j < len(p) and (p[j] == '?' or p[j] == s[i]):
                i += 1
                j += 1

            # Pattern has '*'
            elif j < len(p) and p[j] == '*':
                star = j
                match = i
                j += 1

            # Use the previous '*' to match more characters
            elif star != -1:
                j = star + 1
                match += 1
                i = match

            # No possible match
            else:
                return False

        # Skip remaining '*' characters
        while j < len(p) and p[j] == '*':
            j += 1

        return j == len(p)

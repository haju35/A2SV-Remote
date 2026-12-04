class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        length = 0
        odd_found = False

        for count in freq.values():
            length += (count // 2) * 2

            if count % 2 == 1:
                odd_found = True

        if odd_found:
            length += 1

        return length
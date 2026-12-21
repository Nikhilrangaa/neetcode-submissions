class Solution:
    def scoreOfString(self, s: str) -> int:
        sum = 0

        for i in range(len(s) - 1):
            val1, val2 = ord(s[i]), ord(s[i + 1])
            sum += abs(val1 - val2)

        return sum


        
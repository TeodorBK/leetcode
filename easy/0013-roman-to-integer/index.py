class Solution:
    def romanToInt(self, s: str) -> int:
        print("s:", s)
        roman_dict = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        if len(s) == 1:
            return roman_dict[s]

        reverse_s = s[::-1]
        num = 0
        for i in range(len(reverse_s)):
            if num != 0 and roman_dict[reverse_s[i]] < roman_dict[reverse_s[i - 1]]:
                num -= roman_dict[reverse_s[i]]
            else:
                num += roman_dict[reverse_s[i]]
            
        return num

print(Solution().romanToInt("I"))
print(Solution().romanToInt("II"))
print(Solution().romanToInt("IV"))
print(Solution().romanToInt("V"))
print(Solution().romanToInt("VI"))
print(Solution().romanToInt("VII"))
print(Solution().romanToInt("LVIII"))
print(Solution().romanToInt("MCMXCIV"))
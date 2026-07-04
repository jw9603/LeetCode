'''
1071. Greatest Common Divisor of Strings

For two strings s and t, we say "t divides s" if and only if s == t + t + ... + t (i.e, t is concatenated with itself one or more times).

Given two strings str1 and str2, return the largest string x such that x divides both str1 and str2.
'''
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # str1과 str2를 모두 나눌 수 있는 가장 긴 문자열 x를 반환
        if str1 + str2 != str2 + str1:
            return ""
        from math import gcd
        return str1[:gcd(len(str1), len(str2))]
        
if __name__ == '__main__':
    sol = Solution()
    
    str1, str2 = "ABCABC", "ABC"
    print(f"Example1 result: {sol.gcdOfStrings(str1=str1, str2=str2)}")
    
    str1, str2 = "ABABAB", "ABAB"
    print(f"Example2 result: {sol.gcdOfStrings(str1=str1, str2=str2)}")
    
    str1, str2 = "LEET", "CODE"
    print(f"Example3 result: {sol.gcdOfStrings(str1=str1, str2=str2)}")
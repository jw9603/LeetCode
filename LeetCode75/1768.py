'''
1768. Merge Strings Alternately
You are given two strings word1 and word2. Merge the strings by adding letters in alternating order, starting with word1.
If a string is longer than the other, append the additional letters onto the end of the merged string.

Return the merged string.
'''
class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        merged = []
        for a, b in zip(word1, word2):
            merged.append(a)
            merged.append(b)
        
        i = min(len(word1), len(word2))
        merged.append(word1[i:])
        merged.append(word2[i:])
        return ''.join(merged)
    
if __name__ == '__main__':
    sol = Solution()
    
    word1, word2 = "abcd", "pq"
    print(f"Example1 result: {sol.mergeAlternately(word1=word1, word2=word2)}")
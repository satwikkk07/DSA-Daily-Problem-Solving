#Using sorting to check if two strings are anagrams. If the sorted version of both strings is the same, then they are anagrams of each other.

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        return sorted(s) == sorted(t)

    
obj = Solution()
s = "listen"       
t = "silent"

result = obj.isAnagram(s, t) #"Object" of the Solution class is created and the isAnagram "method" is called with the strings "listen" and "silent". The result will be True since both strings are anagrams of each other.
print(result)  # Output: True         
#Using two hashmaps to count the frequency of characters in both strings and then compare the two hashmaps.


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}

        for i in range(len(s)):
            count_s[s[i]] = count_s.get(s[i], 0) + 1
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        return count_s == count_t

obj = Solution()
s = "anagram"
t = "nagaram"   
result = obj.isAnagram(s, t)
print(result)  # Output: True  1

print(obj.isAnagram("rat", "car"))  # Output: False  2
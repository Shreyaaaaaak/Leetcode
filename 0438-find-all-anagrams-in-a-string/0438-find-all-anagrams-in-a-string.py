class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        k = len(p)
        if k > len(s):
            return []

        p_count = Counter(p)
        window  = Counter(s[:k])
        if window == p_count:
            res = [0]
        else:
            res = []
        for right in range(k,len(s)):
            window[s[right]] += 1
            left_ch = s[right - k]
            window[left_ch] -= 1
            if window[left_ch] == 0:
                del window[left_ch]
            if window == p_count:
                res.append(right - k + 1)

        return res            


            




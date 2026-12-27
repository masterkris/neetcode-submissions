class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # replacement formula 
        # min. replacements needed = window size - max. freq of char in window

        l = 0
        store = {}
        maxLen = 0

        for r in range(len(s)):
            store[s[r]] = 1 + store.get(s[r], 0) 

            while ((r - l + 1) - max(store.values()) > k):
                store[s[l]] -= 1
                
                if store[s[l]] == 0:
                    del store[s[l]]
                
                l += 1
        
            maxLen = max(r - l + 1, maxLen) # update regardless of whether you shrink

        return maxLen
        


        
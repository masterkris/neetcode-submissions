class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # s1 length has to greater than s2

        if len(s1) > len(s2):
            return False
        
        # one map holds s1 char. counts
        # other map holds counts in current s2 window
        # compare maps at each window point to check =

        s1_map = {}

        for c in s1:
            s1_map[c] = 1 + s1_map.get(c, 0)
        
        # slide our window
        l = 0
        s2_map = {}

        for r in range(len(s2)):
           s2_map[s2[r]] = 1 + s2_map.get(s2[r], 0)
           
           # accounts for larger window size
           if (r - l + 1 > len(s1)):
                s2_map[s2[l]] -= 1

                if s2_map[s2[l]] == 0:
                    del s2_map[s2[l]]
                
                l += 1
            
           if s1_map == s2_map:
                return True
        
        return False

            





        
        
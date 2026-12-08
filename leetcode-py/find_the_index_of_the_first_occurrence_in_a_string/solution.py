class Solution:
    # Time: O(n * m)
    # Space: O(1)
    def str_str(self, haystack: str, needle: str) -> int:
        found = False
        needle_len = len(needle)
        haystack_len = len(haystack)
        search_len = haystack_len - needle_len + 1 
        
        i = 0
        k = 0

        while i < search_len and not found:
            j = 0
            k = i 
            
            while j < needle_len:
                if haystack[i] == needle[j]:
                    i += 1
                    j += 1
                    found = j == needle_len
                else:
                    i = k + 1
                    j = needle_len # breaks the loop

        return -1 if not found else k
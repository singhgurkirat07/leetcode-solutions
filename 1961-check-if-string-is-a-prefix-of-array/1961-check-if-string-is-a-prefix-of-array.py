class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        con_s=""

        for a in words:
            con_s+=a

            if con_s==s:
                return True
            
            if len(con_s)>len(s):
                return False
        
        return False
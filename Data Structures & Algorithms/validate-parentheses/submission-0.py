class Solution:
    def isValid(self, s: str) -> bool:

        st=[]
        matching = {')': '(', ']': '[', '}': '{'}

        for ch in s:
            if ch in "([{":
                st.append(ch)
            else:
                if not st or matching[ch]!=st[-1]:
                    return False
                st.pop()
        return len(st)==0
        
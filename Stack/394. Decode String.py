class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        for i in s:
            if i != "]":
                stack.append(i)
            else:
                subst = ""
                while stack[-1] != "[":
                    subst = stack.pop() + subst
                stack.pop()
                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(subst * int(k))
        return "".join(stack)

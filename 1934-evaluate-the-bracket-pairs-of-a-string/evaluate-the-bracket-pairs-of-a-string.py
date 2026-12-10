class Solution(object):
    def evaluate(self, s, knowledge):
        """
        :type s: str
        :type knowledge: List[List[str]]
        :rtype: str
        """
        know_map = {k: v for k, v in knowledge}
        res = []
        key_chars = []
        in_bracket = False

        for ch in s:
            if ch == "(":
                in_bracket = True
                key_chars = []
            elif ch == ")":
                in_bracket = False
                key = "".join(key_chars)
                res.append(know_map.get(key, "?"))
            elif in_bracket:
                key_chars.append(ch)
            else:
                res.append(ch)

        return "".join(res)
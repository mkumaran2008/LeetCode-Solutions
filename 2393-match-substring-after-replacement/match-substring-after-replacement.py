from collections import defaultdict


class Solution(object):
  def matchReplacement(self, s, sub, mappings):
    """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
    n = len(s)
    m = len(sub)
    if m > n:
      return False

    allowed = defaultdict(set)
    for old_ch, new_ch in mappings:
      allowed[old_ch].add(new_ch)

    for start in range(n - m + 1):
      matched = True
      for j in range(m):
        sub_ch = sub[j]
        s_ch = s[start + j]
        if sub_ch != s_ch and s_ch not in allowed[sub_ch]:
          matched = False
          break
      if matched:
        return True

    return False
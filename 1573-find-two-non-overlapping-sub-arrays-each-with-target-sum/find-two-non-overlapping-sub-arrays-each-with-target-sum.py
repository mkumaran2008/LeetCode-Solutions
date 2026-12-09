class Solution(object):

  def minSumOfLengths(self, arr, target):
    """
        :type arr: List[int]
        :type target: int
        :rtype: int
        """
    n = len(arr)
    inf = n + 1
    best_before = [inf] * n

    curr_sum = 0
    start = 0
    best_so_far = inf
    ans = inf

    for end in range(n):
      curr_sum += arr[end]
      while curr_sum > target and start <= end:
        curr_sum -= arr[start]
        start += 1

      if curr_sum == target:
        length = end - start + 1
        if start > 0 and best_before[start - 1] <= n:
          ans = min(ans, length + best_before[start - 1])
        best_so_far = min(best_so_far, length)

      best_before[end] = best_so_far

    return -1 if ans > n else ans
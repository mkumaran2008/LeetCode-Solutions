from collections import defaultdict
import heapq


class Solution(object):

  def shortestPath(self, n, edges, labels, k):
    """
        :type n: int
        :type edges: List[List[int]]
        :type labels: str
        :type k: int
        :rtype: int
        """
    if n == 1:
      return 0

    adj = defaultdict(list)
    for u, v, w in edges:
      adj[u].append((v, w))

    stride = k + 1
    inf = float("inf")
    best = [inf] * (n * stride)

    start_idx = 0 * stride + 1
    best[start_idx] = 0
    heap = [(0, 0, 1)]  # (total_weight, node, consecutive_count)

    while heap:
      cost, u, r = heapq.heappop(heap)
      idx = u * stride + r
      if cost > best[idx]:
        continue
      if u == n - 1:
        return cost

      u_label = labels[u]
      for v, w in adj[u]:
        nr = (r + 1) if u_label == labels[v] else 1
        if nr <= k:
          ncost = cost + w
          v_idx = v * stride + nr
          if ncost < best[v_idx]:
            best[v_idx] = ncost
            heapq.heappush(heap, (ncost, v, nr))

    return -1
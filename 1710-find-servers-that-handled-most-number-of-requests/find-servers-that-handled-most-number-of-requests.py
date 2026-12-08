import heapq

class Solution(object):
    def busiestServers(self, k, arrival, load):
        """
        :type k: int
        :type arrival: List[int]
        :type load: List[int]
        :rtype: List[int]
        """
        free = list(range(k))  # Already a valid min-heap [0, 1, ..., k - 1]
        busy = []              # Min-heap of (end_time, server_id)
        count = [0] * k

        for i, (arr, duration) in enumerate(zip(arrival, load)):
            # Release servers that finished on or before current arrival time
            while busy and busy[0][0] <= arr:
                _, server = heapq.heappop(busy)
                # Shift server ID to preserve circular order starting from index i
                heapq.heappush(free, i + ((server - i) % k))

            # Assign to the next available server if one exists
            if free:
                server = heapq.heappop(free) % k
                count[server] += 1
                heapq.heappush(busy, (arr + duration, server))

        max_requests = max(count)
        return [s for s, c in enumerate(count) if c == max_requests]

import heapq

class Solution:
    def getSkyline(self, buildings: list[list[int]]) -> list[list[int]]:

        events = []

        for left, right, height in buildings:
            events.append((left, -height, right))
            events.append((right, 0, 0))

        events.sort()

        heap = [(0, float("inf"))]
        result = []

        for x, neg_height, right in events:

            if neg_height < 0:
                heapq.heappush(heap, (neg_height, right))

            # Remove buildings that have ended
            while heap[0][1] <= x:
                heapq.heappop(heap)

            current_height = -heap[0][0]

            # Record only when the skyline changes
            if not result or result[-1][1] != current_height:
                result.append([x, current_height])

        return result

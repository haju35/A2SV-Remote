
import heapq

class MedianFinder:

    def __init__(self):
        self.small = []  # Max Heap (smaller half)
        self.large = []  # Min Heap (larger half)

    def addNum(self, num: int) -> None:

        # Add number to max heap
        heapq.heappush(self.small, -num)

        # Move the largest number from small to large
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # Balance the two heaps
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:

        # Odd number of elements
        if len(self.small) > len(self.large):
            return -self.small[0]

        # Even number of elements
        return (-self.small[0] + self.large[0]) / 2


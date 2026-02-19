import heapq
from datetime import datetime

class PriorityQueue:
    def __init__(self):
        self.heap = []
        self.counter = 0  
    
    def enqueue(self, request, priority=0):
        """Добавляет запрос в очередь с приоритетом"""
        timestamp = datetime.now()
        heapq.heappush(self.heap, (-priority, self.counter, timestamp, request))
        self.counter += 1
    
    def dequeue(self):
        """Извлекает самый приоритетный запрос"""
        if not self.heap:
            return None
        priority, counter, timestamp, request = heapq.heappop(self.heap)
        return request
    
    def is_empty(self):
        return len(self.heap) == 0
    
    def size(self):
        return len(self.heap)
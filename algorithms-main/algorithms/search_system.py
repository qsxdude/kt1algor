import heapq
from datetime import datetime
from trie import Trie
from priority_queue import PriorityQueue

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

class SearchSystem:
    def __init__(self):
        self.trie = Trie()
        self.queue = PriorityQueue()

    def add_request(self, prefix, priority=0):
        """Добавляет запрос на автодополнение для префикса"""
        self.queue.enqueue(prefix, priority)

    def process_requests(self):
        """Обрабатывает все запросы в очереди"""
        while not self.queue.is_empty():
            prefix = self.queue.dequeue()
            suggestions = self.trie.autocomplete(prefix)
            print(f"Запрос: '{prefix}' -> Предложения: {suggestions}")

    def load_dictionary(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split('=')
                if len(parts) == 2:
                    word = parts[0]
                    frequency = int(parts[1])
                    self.trie.insert(word, frequency)
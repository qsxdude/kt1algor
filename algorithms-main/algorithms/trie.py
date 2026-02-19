import heapq

class TrieNode:
    def __init__(self):
        self.children = {} 
        self.is_end = False  
        self.frequency = 0  

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word, frequency=1):
        """Добавляет слово в дерево с указанной частотой"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.frequency += frequency
    
    def search(self, word):
        """Проверяет наличие слова в дереве"""
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    
    def _collect_words(self, node, current_word, words):
        """Собирает все слова из поддерева"""
        if node.is_end:
            words.append((current_word, node.frequency))
        
        for char, child_node in node.children.items():
            self._collect_words(child_node, current_word + char, words)
    
    def autocomplete(self, prefix, limit=5):
        """Возвращает топ-5 самых частых слов по префиксу"""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        
        words = []
        self._collect_words(node, prefix, words)
        
        heap = []
        for word, freq in words:
            if len(heap) < limit:
                heapq.heappush(heap, (freq, word))
            else:
                heapq.heappushpop(heap, (freq, word))
        
        result = sorted(heap, key=lambda x: x[0], reverse=True)
        return [word for freq, word in result] 
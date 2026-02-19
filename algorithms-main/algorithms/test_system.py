from search_system import SearchSystem

def test_system():
    """Функция для тестирования системы"""
    system = SearchSystem()
    system.load_dictionary('dictionary.txt')
    
    system.trie.insert("test", 5)
    system.trie.insert("temp", 3)
    system.trie.insert("temperature", 8)
    
    print("Поиск 'test':", system.trie.search("test"))
    print("Поиск 'unknown':", system.trie.search("unknown"))
    
    print("Автодополнение 'te':", system.trie.autocomplete("te"))
    
    system.add_request("te", 1)
    system.add_request("a", 0)
    
    print("\nРазмер очереди:", system.queue.size())
    system.process_requests()

if __name__ == "__main__":
    test_system()
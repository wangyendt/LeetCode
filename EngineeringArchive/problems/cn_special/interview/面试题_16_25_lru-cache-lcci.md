---
id: "面试题 16.25"
slug: "lru-cache-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["design","hash-table","linked-list","doubly-linked-list"]
ac_rate: 55.85447414074875
likes: 212
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lru-cache-lcci/"
leetcode_com_url: "https://leetcode.com/problems/lru-cache-lcci/"
---

# 面试题 16.25. LRU 缓存 / LRU Cache LCCI

## 中文题目

设计和构建一个“最近最少使用”缓存，该缓存会删除最近最少使用的项目。缓存应该从键映射到值(允许你插入和检索特定键对应的值)，并在初始化时指定最大容量。当缓存被填满时，它应该删除最近最少使用的项目。

它应该支持以下操作： 获取数据 `get` 和 写入数据 `put` 。

获取数据 `get(key)` - 如果密钥 (key) 存在于缓存中，则获取密钥的值（总是正数），否则返回 -1。  
 写入数据 `put(key, value)` - 如果密钥不存在，则写入其数据值。当缓存容量达到上限时，它应该在写入新数据之前删除最近最少使用的数据值，从而为新的数据值留出空间。

**示例：**

```
LRUCache cache = new LRUCache( 2 /* 缓存容量 */ );

cache.put(1, 1);
cache.put(2, 2);
cache.get(1);       // 返回  1
cache.put(3, 3);    // 该操作会使得密钥 2 作废
cache.get(2);       // 返回 -1 (未找到)
cache.put(4, 4);    // 该操作会使得密钥 1 作废
cache.get(1);       // 返回 -1 (未找到)
cache.get(3);       // 返回  3
cache.get(4);       // 返回  4
```

## English Statement

Design and build a "least recently used" cache, which evicts the least recently used item. The cache should map from keys to values (allowing you to insert and retrieve a value associ­ated with a particular key) and be initialized with a max size. When it is full, it should evict the least recently used item.

You should implement following operations: `get` and `put`.

Get a value by key: `get(key)` - If key is in the cache, return the value, otherwise return -1.  
 Write a key-value pair to the cache: `put(key, value)` - If the key is not in the cache, then write its value to the cache. Evict the least recently used item before writing if necessary.

**Example:**

```
LRUCache cache = new LRUCache( 2 /* capacity */ );

cache.put(1, 1);
cache.put(2, 2);
cache.get(1);       // returns 1
cache.put(3, 3);    // evicts key 2
cache.get(2);       // returns -1 (not found)
cache.put(4, 4);    // evicts key 1
cache.get(1);       // returns -1 (not found)
cache.get(3);       // returns 3
cache.get(4);       // returns 4
```

## Hints

- 首先明确问题。你到底想要什么功能？
- 什么数据结构对查找最有用？维护元素顺序最有用的数据结构是什么？
- 散列表和双向链表都很有用。你能把这两者结合起来吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class LRUCache:

    def __init__(self, capacity: int):
        

    def get(self, key: int) -> int:
        

    def put(self, key: int, value: int) -> None:
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
```

## C++ Starter Code

```cpp
class LRUCache {
public:
    LRUCache(int capacity) {
        
    }
    
    int get(int key) {
        
    }
    
    void put(int key, int value) {
        
    }
};

/**
 * Your LRUCache object will be instantiated and called as such:
 * LRUCache* obj = new LRUCache(capacity);
 * int param_1 = obj->get(key);
 * obj->put(key,value);
 */
```

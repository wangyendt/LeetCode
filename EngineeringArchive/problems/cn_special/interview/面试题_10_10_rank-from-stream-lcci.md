---
id: "面试题 10.10"
slug: "rank-from-stream-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["design","binary-indexed-tree","binary-search","data-stream"]
ac_rate: 62.8950448692938
likes: 50
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rank-from-stream-lcci/"
leetcode_com_url: "https://leetcode.com/problems/rank-from-stream-lcci/"
---

# 面试题 10.10. 数字流的秩 / Rank from Stream LCCI

## 中文题目

假设你正在读取一串整数。每隔一段时间，你希望能找出数字 x 的秩(小于或等于 x 的值的个数)。请实现数据结构和算法来支持这些操作，也就是说：

实现 `track(int x)` 方法，每读入一个数字都会调用该方法；

实现 `getRankOfNumber(int x)` 方法，返回小于或等于 x 的值的个数。

**注意：**本题相对原题稍作改动

**示例：**

```
输入：
["StreamRank", "getRankOfNumber", "track", "getRankOfNumber"]
[[], [1], [0], [0]]
输出：
[null,0,null,1]
```

**提示：**

- `x <= 50000`
- `track` 和 `getRankOfNumber` 方法的调用次数均不超过 2000 次

## English Statement

Imagine you are reading in a stream of integers. Periodically, you wish to be able to look up the rank of a number `x` (the number of values less than or equal to `x`). lmplement the data structures and algorithms to support these operations. That is, implement the method `track (int x)`, which is called when each number is generated, and the method `getRankOfNumber(int x)`, which returns the number of values less than or equal to `x`.

**Note:** This problem is slightly different from the original one in the book.

**Example:**

```
Input:
["StreamRank", "getRankOfNumber", "track", "getRankOfNumber"]
[[], [1], [0], [0]]
Output:
[null,0,null,1]
```

**Note:**

- `x <= 50000`
- The number of calls of both `track` and `getRankOfNumber` methods are less than or equal to 2000.

## Hints

- 使用数组存在的问题是插入一个数字会比较慢。我们还能使用其他的数据结构吗？
- 二叉搜索树效果好吗？
- 考虑一个二叉搜索树，其中每个节点存储一些额外的数据。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class StreamRank:

    def __init__(self):
        

    def track(self, x: int) -> None:
        

    def getRankOfNumber(self, x: int) -> int:
        


# Your StreamRank object will be instantiated and called as such:
# obj = StreamRank()
# obj.track(x)
# param_2 = obj.getRankOfNumber(x)
```

## C++ Starter Code

```cpp
class StreamRank {
public:
    StreamRank() {
        
    }
    
    void track(int x) {
        
    }
    
    int getRankOfNumber(int x) {
        
    }
};

/**
 * Your StreamRank object will be instantiated and called as such:
 * StreamRank* obj = new StreamRank();
 * obj->track(x);
 * int param_2 = obj->getRankOfNumber(x);
 */
```

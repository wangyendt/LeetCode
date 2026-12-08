---
id: "LCR 160"
slug: "shu-ju-liu-zhong-de-zhong-wei-shu-lcof"
difficulty: "Hard"
category: "Algorithms"
tags: ["design","two-pointers","data-stream","sorting","heap-priority-queue"]
ac_rate: 58.24866310160428
likes: 484
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shu-ju-liu-zhong-de-zhong-wei-shu-lcof/"
leetcode_com_url: "https://leetcode.com/problems/shu-ju-liu-zhong-de-zhong-wei-shu-lcof/"
---

# LCR 160. 数据流中的中位数

## 中文题目

**中位数** 是有序整数列表中的中间值。如果列表的大小是偶数，则没有中间值，中位数是两个中间值的平均值。

例如，  
 `[2,3,4]` 的中位数是 `3`  
 `[2,3]` 的中位数是 `(2 + 3) / 2 = 2.5`  
 设计一个支持以下两种操作的数据结构：

- `void addNum(int num)` - 从数据流中添加一个整数到数据结构中。
- `double findMedian()` - 返回目前所有元素的中位数。

**示例 1：**

```
输入：
["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"]
[[],[1],[2],[],[3],[]]
输出：[null,null,null,1.50000,null,2.00000]
```

**示例 2：**

```
输入：
["MedianFinder","addNum","findMedian","addNum","findMedian"]
[[],[2],[],[3],[]]
输出：[null,null,2.00000,null,2.50000]
```

**提示：**

- 最多会对 `addNum、findMedian` 进行 `50000` 次调用。

注意：本题与主站 295 题相同：[https://leetcode.cn/problems/find-median-from-data-stream/](https://leetcode.cn/problems/find-median-from-data-stream/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class MedianFinder:

    def __init__(self):
        """
        initialize your data structure here.
        """
        

    def addNum(self, num: int) -> None:
        

    def findMedian(self) -> float:
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()
```

## C++ Starter Code

```cpp
class MedianFinder {
public:
    /** initialize your data structure here. */
    MedianFinder() {
        
    }
    
    void addNum(int num) {
        
    }
    
    double findMedian() {
        
    }
};

/**
 * Your MedianFinder object will be instantiated and called as such:
 * MedianFinder* obj = new MedianFinder();
 * obj->addNum(num);
 * double param_2 = obj->findMedian();
 */
```

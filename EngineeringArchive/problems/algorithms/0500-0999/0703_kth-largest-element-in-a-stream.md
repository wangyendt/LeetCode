---
id: "703"
slug: "kth-largest-element-in-a-stream"
difficulty: "Easy"
category: "Algorithms"
tags: ["tree","design","binary-search-tree","binary-tree","data-stream","heap-priority-queue"]
ac_rate: 53.70170365467024
likes: 542
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/kth-largest-element-in-a-stream/"
leetcode_com_url: "https://leetcode.com/problems/kth-largest-element-in-a-stream/"
---

# 703. 数据流中的第 K 大元素 / Kth Largest Element in a Stream

## 中文题目

设计一个找到数据流中第 `k` 大元素的类（class）。注意是排序后的第 `k` 大元素，不是第 `k` 个不同的元素。

请实现 `KthLargest` 类：

- `KthLargest(int k, int[] nums)` 使用整数 `k` 和整数流 `nums` 初始化对象。
- `int add(int val)` 将 `val` 插入数据流 `nums` 后，返回当前数据流中第 `k` 大的元素。

**示例 1：**

**输入：**  
 \["KthLargest", "add", "add", "add", "add", "add"\]  
 \[\[3, \[4, 5, 8, 2\]\], \[3\], \[5\], \[10\], \[9\], \[4\]\]

**输出：**\[null, 4, 5, 5, 8, 8\]

**解释：**

KthLargest kthLargest = new KthLargest(3, \[4, 5, 8, 2\]);  
 kthLargest.add(3); // 返回 4  
 kthLargest.add(5); // 返回 5  
 kthLargest.add(10); // 返回 5  
 kthLargest.add(9); // 返回 8  
 kthLargest.add(4); // 返回 8

**示例 2：**

**输入：**  
 \["KthLargest", "add", "add", "add", "add"\]  
 \[\[4, \[7, 7, 7, 7, 8, 3\]\], \[2\], \[10\], \[9\], \[9\]\]

**输出：**\[null, 7, 7, 7, 8\]

**解释：**

KthLargest kthLargest = new KthLargest(4, \[7, 7, 7, 7, 8, 3\]);  
 kthLargest.add(2); // 返回 7  
 kthLargest.add(10); // 返回 7  
 kthLargest.add(9); // 返回 7  
 kthLargest.add(9); // 返回 8

**提示：**

- `0 <= nums.length <= 104`
- `1 <= k <= nums.length + 1`
- `-104 <= nums[i] <= 104`
- `-104 <= val <= 104`
- 最多调用 `add` 方法 `104` 次

## English Statement

You are part of a university admissions office and need to keep track of the `kth` highest test score from applicants in real-time. This helps to determine cut-off marks for interviews and admissions dynamically as new applicants submit their scores.

You are tasked to implement a class which, for a given integer `k`, maintains a stream of test scores and continuously returns the `k`th highest test score **after** a new score has been submitted. More specifically, we are looking for the `k`th highest score in the sorted list of all scores.

Implement the `KthLargest` class:

- `KthLargest(int k, int[] nums)` Initializes the object with the integer `k` and the stream of test scores `nums`.
- `int add(int val)` Adds a new test score `val` to the stream and returns the element representing the `kth` largest element in the pool of test scores so far.

**Example 1:**

**Input:**  
 \["KthLargest", "add", "add", "add", "add", "add"\]  
 \[\[3, \[4, 5, 8, 2\]\], \[3\], \[5\], \[10\], \[9\], \[4\]\]

**Output:** \[null, 4, 5, 5, 8, 8\]

**Explanation:**

KthLargest kthLargest = new KthLargest(3, \[4, 5, 8, 2\]);  
 kthLargest.add(3); // return 4  
 kthLargest.add(5); // return 5  
 kthLargest.add(10); // return 5  
 kthLargest.add(9); // return 8  
 kthLargest.add(4); // return 8

**Example 2:**

**Input:**  
 \["KthLargest", "add", "add", "add", "add"\]  
 \[\[4, \[7, 7, 7, 7, 8, 3\]\], \[2\], \[10\], \[9\], \[9\]\]

**Output:** \[null, 7, 7, 7, 8\]

**Explanation:**

KthLargest kthLargest = new KthLargest(4, \[7, 7, 7, 7, 8, 3\]);  
 kthLargest.add(2); // return 7  
 kthLargest.add(10); // return 7  
 kthLargest.add(9); // return 7  
 kthLargest.add(9); // return 8

**Constraints:**

- `0 <= nums.length <= 104`
- `1 <= k <= nums.length + 1`
- `-104 <= nums[i] <= 104`
- `-104 <= val <= 104`
- At most `104` calls will be made to `add`.

## Hints

_No hints available._

## Similar Questions

- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [求出 MK 平均值](https://leetcode.cn/problems/finding-mk-average/) (Hard)
- [序列顺序查询](https://leetcode.cn/problems/sequentially-ordinal-rank-tracker/) (Hard)

## Python3 Starter Code

```python
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        

    def add(self, val: int) -> int:
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
```

## C++ Starter Code

```cpp
class KthLargest {
public:
    KthLargest(int k, vector<int>& nums) {
        
    }
    
    int add(int val) {
        
    }
};

/**
 * Your KthLargest object will be instantiated and called as such:
 * KthLargest* obj = new KthLargest(k, nums);
 * int param_1 = obj->add(val);
 */
```

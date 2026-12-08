---
id: "347"
slug: "top-k-frequent-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","divide-and-conquer","bucket-sort","counting","quickselect","sorting","heap-priority-queue"]
ac_rate: 66.27938661665068
likes: 2252
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/top-k-frequent-elements/"
leetcode_com_url: "https://leetcode.com/problems/top-k-frequent-elements/"
---

# 347. 前 K 个高频元素 / Top K Frequent Elements

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你返回其中出现频率前 `k` 高的元素。你可以按 **任意顺序** 返回答案。

**示例 1：**

**输入：**nums = \[1,1,1,2,2,3\], k = 2

**输出：**\[1,2\]

**示例 2：**

**输入：**nums = \[1\], k = 1

**输出：**\[1\]

**示例 3：**

**输入：**nums = \[1,2,1,2,1,2,3,1,3,2\], k = 2

**输出：**\[1,2\]

**提示：**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`
- `k` 的取值范围是 `[1, 数组中不相同的元素的个数]`
- 题目数据保证答案唯一，换句话说，数组中前 `k` 个高频元素的集合是唯一的

**进阶：**你所设计算法的时间复杂度 **必须** 优于 `O(n log n)` ，其中 `n` 是数组大小。

## English Statement

Given an integer array `nums` and an integer `k`, return *the* `k` *most frequent elements*. You may return the answer in **any order**.

**Example 1:**

**Input:** nums = \[1,1,1,2,2,3\], k = 2

**Output:** \[1,2\]

**Example 2:**

**Input:** nums = \[1\], k = 1

**Output:** \[1\]

**Example 3:**

**Input:** nums = \[1,2,1,2,1,2,3,1,3,2\], k = 2

**Output:** \[1,2\]

**Constraints:**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`
- `k` is in the range `[1, the number of unique elements in the array]`.
- It is **guaranteed** that the answer is **unique**.

**Follow up:** Your algorithm's time complexity must be better than `O(n log n)`, where n is the array's size.

## Hints

_No hints available._

## Similar Questions

- [统计词频](https://leetcode.cn/problems/word-frequency/) (Medium)
- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/) (Medium)
- [分割数组为连续子序列](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/) (Medium)
- [前K个高频单词](https://leetcode.cn/problems/top-k-frequent-words/) (Medium)
- [最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin/) (Medium)
- [按受欢迎程度排列功能](https://leetcode.cn/problems/sort-features-by-popularity/) (Medium)
- [最多单词数的发件人](https://leetcode.cn/problems/sender-with-largest-word-count/) (Medium)
- [出现最频繁的偶数元素](https://leetcode.cn/problems/most-frequent-even-element/) (Easy)
- [链表频率](https://leetcode.cn/problems/linked-list-frequency/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        
    }
};
```

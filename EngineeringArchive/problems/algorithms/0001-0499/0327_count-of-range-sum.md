---
id: "327"
slug: "count-of-range-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","binary-search","divide-and-conquer","ordered-set","treap","merge-sort"]
ac_rate: 41.159852409526295
likes: 624
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-of-range-sum/"
leetcode_com_url: "https://leetcode.com/problems/count-of-range-sum/"
---

# 327. 区间和的个数 / Count of Range Sum

## 中文题目

给你一个整数数组 `nums` 以及两个整数 `lower` 和 `upper` 。求数组中，值位于范围 `[lower, upper]` （包含 `lower` 和 `upper`）之内的 **区间和的个数** 。

**区间和** `S(i, j)` 表示在 `nums` 中，位置从 `i` 到 `j` 的元素之和，包含 `i` 和 `j` (`i` ≤ `j`)。

**示例 1：**

```
输入：nums = [-2,5,-1], lower = -2, upper = 2
输出：3
解释：存在三个区间：[0,0]、[2,2] 和 [0,2] ，对应的区间和分别是：-2 、-1 、2 。
```

**示例 2：**

```
输入：nums = [0], lower = 0, upper = 0
输出：1
```

**提示：**

- `1 <= nums.length <= 105`
- `-231 <= nums[i] <= 231 - 1`
- `-105 <= lower <= upper <= 105`
- 题目数据保证答案是一个 **32 位** 的整数

## English Statement

Given an integer array `nums` and two integers `lower` and `upper`, return *the number of range sums that lie in* `[lower, upper]` *inclusive*.

Range sum `S(i, j)` is defined as the sum of the elements in `nums` between indices `i` and `j` inclusive, where `i <= j`.

**Example 1:**

```
Input: nums = [-2,5,-1], lower = -2, upper = 2
Output: 3
Explanation: The three ranges are: [0,0], [2,2], and [0,2] and their respective sums are: -2, -1, 2.
```

**Example 2:**

```
Input: nums = [0], lower = 0, upper = 0
Output: 1
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-231 <= nums[i] <= 231 - 1`
- `-105 <= lower <= upper <= 105`
- The answer is **guaranteed** to fit in a **32-bit** integer.

## Hints

_No hints available._

## Similar Questions

- [计算右侧小于当前元素的个数](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/) (Hard)
- [翻转对](https://leetcode.cn/problems/reverse-pairs/) (Hard)
- [统计公平数对的数目](https://leetcode.cn/problems/count-the-number-of-fair-pairs/) (Medium)
- [可行数组的数目](https://leetcode.cn/problems/find-the-number-of-copy-arrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countRangeSum(vector<int>& nums, int lower, int upper) {
        
    }
};
```

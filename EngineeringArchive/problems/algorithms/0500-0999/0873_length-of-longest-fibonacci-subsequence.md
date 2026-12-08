---
id: "873"
slug: "length-of-longest-fibonacci-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming"]
ac_rate: 56.231647489864535
likes: 434
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/length-of-longest-fibonacci-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/"
---

# 873. 最长的斐波那契子序列的长度 / Length of Longest Fibonacci Subsequence

## 中文题目

如果序列 `x1, x2, ..., xn` 满足下列条件，就说它是 *斐波那契式* 的：

- `n >= 3`
- 对于所有 `i + 2 <= n`，都有 `xi + xi+1 == xi+2`

给定一个 **严格递增** 的正整数数组形成序列 `arr` ，找到 `arr` 中最长的斐波那契式的子序列的长度。如果不存在，返回 `0` 。

**子序列** 是通过从另一个序列 `arr` 中删除任意数量的元素（包括删除 0 个元素）得到的，同时不改变剩余元素顺序。例如，`[3, 5, 8]` 是 `[3, 4, 5, 6, 7, 8]` 的子序列。

**示例 1：**

```
输入: arr = [1,2,3,4,5,6,7,8]
输出: 5
解释: 最长的斐波那契式子序列为 [1,2,3,5,8] 。
```

**示例 2：**

```
输入: arr = [1,3,7,11,12,14,18]
输出: 3
解释: 最长的斐波那契式子序列有 [1,11,12]、[3,11,14] 以及 [7,11,18] 。
```

**提示：**

- `3 <= arr.length <= 1000`
- `1 <= arr[i] < arr[i + 1] <= 109`

## English Statement

A sequence `x1, x2, ..., xn` is *Fibonacci-like* if:

- `n >= 3`
- `xi + xi+1 == xi+2` for all `i + 2 <= n`

Given a **strictly increasing** array `arr` of positive integers forming a sequence, return *the **length** of the longest Fibonacci-like subsequence of* `arr`. If one does not exist, return `0`.

A **subsequence** is derived from another sequence `arr` by deleting any number of elements (including none) from `arr`, without changing the order of the remaining elements. For example, `[3, 5, 8]` is a subsequence of `[3, 4, 5, 6, 7, 8]`.

**Example 1:**

```
Input: arr = [1,2,3,4,5,6,7,8]
Output: 5
Explanation: The longest subsequence that is fibonacci-like: [1,2,3,5,8].
```

**Example 2:**

```
Input: arr = [1,3,7,11,12,14,18]
Output: 3
Explanation: The longest subsequence that is fibonacci-like: [1,11,12], [3,11,14] or [7,11,18].
```

**Constraints:**

- `3 <= arr.length <= 1000`
- `1 <= arr[i] < arr[i + 1] <= 109`

## Hints

- Can we use dynamic programming here?
- Consider a sequence ending at index `iarr[i]`, which can be done in linear time per element.

## Similar Questions

- [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def lenLongestFibSubseq(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lenLongestFibSubseq(vector<int>& arr) {
        
    }
};
```

---
id: "2866"
slug: "beautiful-towers-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 47.183974211374625
likes: 160
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/beautiful-towers-ii/"
leetcode_com_url: "https://leetcode.com/problems/beautiful-towers-ii/"
---

# 2866. 美丽塔 II / Beautiful Towers II

## 中文题目

给你一个长度为 `n` 下标从 **0** 开始的整数数组 `maxHeights` 。

你的任务是在坐标轴上建 `n` 座塔。第 `i` 座塔的下标为 `i` ，高度为 `heights[i]` 。

如果以下条件满足，我们称这些塔是 **美丽** 的：

1. `1 <= heights[i] <= maxHeights[i]`
2. `heights` 是一个 **山脉** 数组。

如果存在下标 `i` 满足以下条件，那么我们称数组 `heights` 是一个 **山脉** 数组：

- 对于所有 `0 < j <= i` ，都有 `heights[j - 1] <= heights[j]`
- 对于所有 `i <= k < n - 1` ，都有 `heights[k + 1] <= heights[k]`

请你返回满足 **美丽塔** 要求的方案中，**高度和的最大值** 。

**示例 1：**

```
输入：maxHeights = [5,3,4,1,1]
输出：13
解释：和最大的美丽塔方案为 heights = [5,3,3,1,1] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i]  
- heights 是个山脉数组，峰值在 i = 0 处。
13 是所有美丽塔方案中的最大高度和。
```

**示例 2：**

```
输入：maxHeights = [6,5,3,9,2,7]
输出：22
解释： 和最大的美丽塔方案为 heights = [3,3,3,9,2,2] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i]
- heights 是个山脉数组，峰值在 i = 3 处。
22 是所有美丽塔方案中的最大高度和。
```

**示例 3：**

```
输入：maxHeights = [3,2,5,5,2,3]
输出：18
解释：和最大的美丽塔方案为 heights = [2,2,5,5,2,2] ，这是一个美丽塔方案，因为：
- 1 <= heights[i] <= maxHeights[i]
- heights 是个山脉数组，最大值在 i = 2 处。
注意，在这个方案中，i = 3 也是一个峰值。
18 是所有美丽塔方案中的最大高度和。
```

**提示：**

- `1 <= n == maxHeights.length <= 105`
- `1 <= maxHeights[i] <= 109`

## English Statement

You are given a **0-indexed** array `maxHeights` of `n` integers.

You are tasked with building `n` towers in the coordinate line. The `ith` tower is built at coordinate `i` and has a height of `heights[i]`.

A configuration of towers is **beautiful** if the following conditions hold:

1. `1 <= heights[i] <= maxHeights[i]`
2. `heights` is a **mountain** array.

Array `heights` is a **mountain** if there exists an index `i` such that:

- For all `0 < j <= i`, `heights[j - 1] <= heights[j]`
- For all `i <= k < n - 1`, `heights[k + 1] <= heights[k]`

Return *the **maximum possible sum of heights** of a beautiful configuration of towers*.

**Example 1:**

```
Input: maxHeights = [5,3,4,1,1]
Output: 13
Explanation: One beautiful configuration with a maximum sum is heights = [5,3,3,1,1]. This configuration is beautiful since:
- 1 <= heights[i] <= maxHeights[i]  
- heights is a mountain of peak i = 0.
It can be shown that there exists no other beautiful configuration with a sum of heights greater than 13.
```

**Example 2:**

```
Input: maxHeights = [6,5,3,9,2,7]
Output: 22
Explanation: One beautiful configuration with a maximum sum is heights = [3,3,3,9,2,2]. This configuration is beautiful since:
- 1 <= heights[i] <= maxHeights[i]
- heights is a mountain of peak i = 3.
It can be shown that there exists no other beautiful configuration with a sum of heights greater than 22.
```

**Example 3:**

```
Input: maxHeights = [3,2,5,5,2,3]
Output: 18
Explanation: One beautiful configuration with a maximum sum is heights = [2,2,5,5,2,2]. This configuration is beautiful since:
- 1 <= heights[i] <= maxHeights[i]
- heights is a mountain of peak i = 2. 
Note that, for this configuration, i = 3 can also be considered a peak.
It can be shown that there exists no other beautiful configuration with a sum of heights greater than 18.
```

**Constraints:**

- `1 <= n == maxHeights.length <= 105`
- `1 <= maxHeights[i] <= 109`

## Hints

- Try all the possible indices `i` as the peak.
- Let `left[i]` be the maximum sum of heights for the prefix `0, …, i` when index `i` is the peak.
- Let `right[i]` be the maximum sum of heights for suffix `i, …, (n - 1)` when `i` is the peak
- Compute values of `left[i]` from left to right using DP. For each `i` from `0` to `n - 1`, `left[i] = maxHeights * (i - j) + answer[j]`, where `j` is the rightmost index to the left of `i` such that ` maxHeights[j] < maxHeights[i]  `.
- For each `i` from `n - 1` to `0`, `right[i] = maxHeights * (j - i) + answer[j]`, where `j` is the leftmost index to the right of `i` such that ` maxHeights[j] < maxHeights[i]  `.

## Similar Questions

- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [你能拿走的最大图书数量](https://leetcode.cn/problems/maximum-number-of-books-you-can-take/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSumOfHeights(vector<int>& maxHeights) {
        
    }
};
```

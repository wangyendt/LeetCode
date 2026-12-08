---
id: "2865"
slug: "beautiful-towers-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 59.20151640800853
likes: 84
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/beautiful-towers-i/"
leetcode_com_url: "https://leetcode.com/problems/beautiful-towers-i/"
---

# 2865. 美丽塔 I / Beautiful Towers I

## 中文题目

给定一个包含 `n` 个整数的数组 `heights` 表示 `n` 座连续的塔中砖块的数量。你的任务是移除一些砖块来形成一个 **山脉状** 的塔排列。在这种布置中，塔高度先是非递减，有一个或多个连续塔达到最大峰值，然后非递增排列。

返回满足山脉状塔排列的方案中，**高度和的最大值** 。

**示例 1：**

```
输入：maxHeights = [5,3,4,1,1]
输出：13
解释：我们移除一些砖块来形成 heights = [5,3,3,1,1]，峰值位于下标 0。
```

**示例 2：**

```
输入：maxHeights = [6,5,3,9,2,7]
输出：22
解释：我们移除一些砖块来形成 heights = [3,3,3,9,2,2]，峰值位于下标 3。
```

**示例 3：**

```
输入：maxHeights = [3,2,5,5,2,3]
输出：18
解释：我们移除一些砖块来形成 heights = [2,2,5,5,2,2]，峰值位于下标 2 或 3。
```

**提示：**

- `1 <= n == heights.length <= 103`
- `1 <= heights[i] <= 109`

## English Statement

You are given an array `heights` of `n` integers representing the number of bricks in `n` consecutive towers. Your task is to remove some bricks to form a **mountain-shaped** tower arrangement. In this arrangement, the tower heights are non-decreasing, reaching a maximum peak value with one or multiple consecutive towers and then non-increasing.

Return the **maximum possible sum** of heights of a mountain-shaped tower arrangement.

**Example 1:**

**Input:** heights = \[5,3,4,1,1\]

**Output:** 13

**Explanation:**

We remove some bricks to make `heights = [5,3,3,1,1]`, the peak is at index 0.

**Example 2:**

**Input:** heights = \[6,5,3,9,2,7\]

**Output:** 22

**Explanation:**

We remove some bricks to make `heights = [3,3,3,9,2,2]`, the peak is at index 3.

**Example 3:**

**Input:** heights = \[3,2,5,5,2,3\]

**Output:** 18

**Explanation:**

We remove some bricks to make `heights = [2,2,5,5,2,2]`, the peak is at index 2 or 3.

**Constraints:**

- `1 <= n == heights.length <= 103`
- `1 <= heights[i] <= 109`

## Hints

- Try all the possible indices `i` as the peak.
- If `i` is the peak, `i-1th` element, and `heights[j] = min(heights[j], heights[j + 1])` for ` 0 <= j < i  `
- If `i` is the peak, start from `i+1th` element, heights\[j\] = min(heights\[j\], heights\[j - 1\]) for `i < j < heights.size()`

## Similar Questions

- [有效的山脉数组](https://leetcode.cn/problems/valid-mountain-array/) (Easy)
- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [你能拿走的最大图书数量](https://leetcode.cn/problems/maximum-number-of-books-you-can-take/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumSumOfHeights(vector<int>& heights) {
        
    }
};
```

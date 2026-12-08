---
id: "3301"
slug: "maximize-the-total-height-of-unique-towers"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 46.89992097133415
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-total-height-of-unique-towers/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-total-height-of-unique-towers/"
---

# 3301. 高度互不相同的最大塔高和 / Maximize the Total Height of Unique Towers

## 中文题目

给你一个数组 `maximumHeight` ，其中 `maximumHeight[i]` 表示第 `i` 座塔可以达到的 **最大** 高度。

你的任务是给每一座塔分别设置一个高度，使得：

1. 第 `i` 座塔的高度是一个正整数，且不超过 `maximumHeight[i]` 。
2. 所有塔的高度互不相同。

请你返回设置完所有塔的高度后，可以达到的 **最大** 总高度。如果没有合法的设置，返回 `-1` 。

**示例 1：**

**输入：**maximumHeight = \[2,3,4,3\]

**输出：**10

**解释：**

我们可以将塔的高度设置为：`[1, 2, 4, 3]` 。

**示例 2：**

**输入：**maximumHeight = \[15,10\]

**输出：**25

**解释：**

我们可以将塔的高度设置为：`[15, 10]` 。

**示例 3：**

**输入：**maximumHeight = \[2,2,1\]

**输出：**-1

**解释：**

无法设置塔的高度为正整数且高度互不相同。

**提示：**

- `1 <= maximumHeight.length <= 105`
- `1 <= maximumHeight[i] <= 109`

## English Statement

You are given an array `maximumHeight`, where `maximumHeight[i]` denotes the **maximum** height the `ith` tower can be assigned.

Your task is to assign a height to each tower so that:

1. The height of the `ith` tower is a positive integer and does not exceed `maximumHeight[i]`.
2. No two towers have the same height.

Return the **maximum** possible total sum of the tower heights. If it's not possible to assign heights, return `-1`.

**Example 1:**

**Input:** maximumHeight = \[2,3,4,3\]

**Output:** 10

**Explanation:**

We can assign heights in the following way: `[1, 2, 4, 3]`.

**Example 2:**

**Input:** maximumHeight = \[15,10\]

**Output:** 25

**Explanation:**

We can assign heights in the following way: `[15, 10]`.

**Example 3:**

**Input:** maximumHeight = \[2,2,1\]

**Output:** -1

**Explanation:**

It's impossible to assign positive heights to each index so that no two towers have the same height.

**Constraints:**

- `1 <= maximumHeight.length <= 105`
- `1 <= maximumHeight[i] <= 109`

## Hints

- Sort the array `maximumHeight` in descending order.
- After sorting, it can be seen that the maximum height that we can assign to the `ith` element is `min(maximumHeight[i], maximumHeight[i - 1] - 1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumTotalSum(self, maximumHeight: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumTotalSum(vector<int>& maximumHeight) {
        
    }
};
```

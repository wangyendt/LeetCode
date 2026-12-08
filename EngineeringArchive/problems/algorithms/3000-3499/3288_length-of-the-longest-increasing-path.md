---
id: "3288"
slug: "length-of-the-longest-increasing-path"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","sorting","longest-increasing-subsequence"]
ac_rate: 26.09573583560993
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/length-of-the-longest-increasing-path/"
leetcode_com_url: "https://leetcode.com/problems/length-of-the-longest-increasing-path/"
---

# 3288. 最长上升路径的长度 / Length of the Longest Increasing Path

## 中文题目

给你一个长度为 `n` 的二维整数数组 `coordinates` 和一个整数 `k` ，其中 `0 <= k < n` 。

`coordinates[i] = [xi, yi]` 表示二维平面里一个点 `(xi, yi)` 。

如果一个点序列 `(x1, y1)`, `(x2, y2)`, `(x3, y3)`, ..., `(xm, ym)` 满足以下条件，那么我们称它是一个长度为 `m` 的 **上升序列** ：

- 对于所有满足 `1 <= i < m` 的 `i` 都有 `xi < xi + 1` 且 `yi < yi + 1` 。
- 对于所有 `1 <= i <= m` 的 `i` 对应的点 `(xi, yi)` 都在给定的坐标数组里。

请你返回包含坐标 `coordinates[k]` 的 **最长上升路径** 的长度。

**示例 1：**

**输入：**coordinates = \[\[3,1\],\[2,2\],\[4,1\],\[0,0\],\[5,3\]\], k = 1

**输出：**3

**解释：**

`(0, 0)` ，`(2, 2)` ，`(5, 3)` 是包含坐标 `(2, 2)` 的最长上升路径。

**示例 2：**

**输入：**coordinates = \[\[2,1\],\[7,0\],\[5,6\]\], k = 2

**输出：**2

**解释：**

`(2, 1)` ，`(5, 6)` 是包含坐标 `(5, 6)` 的最长上升路径。

**提示：**

- `1 <= n == coordinates.length <= 105`
- `coordinates[i].length == 2`
- `0 <= coordinates[i][0], coordinates[i][1] <= 109`
- `coordinates` 中的元素 **互不相同** 。
- `0 <= k <= n - 1`

## English Statement

You are given a 2D array of integers `coordinates` of length `n` and an integer `k`, where `0 <= k < n`.

`coordinates[i] = [xi, yi]` indicates the point `(xi, yi)` in a 2D plane.

An **increasing path** of length `m` is defined as a list of points `(x1, y1)`, `(x2, y2)`, `(x3, y3)`, ..., `(xm, ym)` such that:

- `xi < xi + 1` and `yi < yi + 1` for all `i` where `1 <= i < m`.
- `(xi, yi)` is in the given coordinates for all `i` where `1 <= i <= m`.

Return the **maximum** length of an **increasing path** that contains `coordinates[k]`.

**Example 1:**

**Input:** coordinates = \[\[3,1\],\[2,2\],\[4,1\],\[0,0\],\[5,3\]\], k = 1

**Output:** 3

**Explanation:**

`(0, 0)`, `(2, 2)`, `(5, 3)` is the longest increasing path that contains `(2, 2)`.

**Example 2:**

**Input:** coordinates = \[\[2,1\],\[7,0\],\[5,6\]\], k = 2

**Output:** 2

**Explanation:**

`(2, 1)`, `(5, 6)` is the longest increasing path that contains `(5, 6)`.

**Constraints:**

- `1 <= n == coordinates.length <= 105`
- `coordinates[i].length == 2`
- `0 <= coordinates[i][0], coordinates[i][1] <= 109`
- All elements in `coordinates` are **distinct**.
- `0 <= k <= n - 1`

## Hints

- Only keep coordinates with both `x` and `y` being strictly less than `coordinates[k]`.
- Sort them by `x`’s, in the case of equal, the `y` values should be decreasing.
- Calculate LIS only using `y` values.
- Do the same for coordinates with both `x` and `y` being strictly larger than `coordinates[k]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxPathLength(self, coordinates: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPathLength(vector<vector<int>>& coordinates, int k) {
        
    }
};
```

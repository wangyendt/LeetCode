---
id: "3143"
slug: "maximum-points-inside-the-square"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","binary-search","sorting"]
ac_rate: 53.76086817201085
likes: 59
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-points-inside-the-square/"
leetcode_com_url: "https://leetcode.com/problems/maximum-points-inside-the-square/"
---

# 3143. 正方形中的最多点数 / Maximum Points Inside the Square

## 中文题目

给你一个二维数组 `points` 和一个字符串 `s` ，其中 `points[i]` 表示第 `i` 个点的坐标，`s[i]` 表示第 `i` 个点的 **标签** 。

如果一个正方形的中心在 `(0, 0)` ，所有边都平行于坐标轴，且正方形内 **不** 存在标签相同的两个点，那么我们称这个正方形是 **合法** 的。

请你返回 **合法** 正方形中可以包含的 **最多** 点数。

**注意：**

- 如果一个点位于正方形的边上或者在边以内，则认为该点位于正方形内。
- 正方形的边长可以为零。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/03/29/3708-tc1.png)

**输入：**points = \[\[2,2\],\[-1,-2\],\[-4,4\],\[-3,1\],\[3,-3\]\], s = "abdca"

**输出：**2

**解释：**

边长为 4 的正方形包含两个点 `points[0]` 和 `points[1]` 。

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/03/29/3708-tc2.png)

**输入：**points = \[\[1,1\],\[-2,-2\],\[-2,2\]\], s = "abb"

**输出：**1

**解释：**

边长为 2 的正方形包含 1 个点 `points[0]` 。

**示例 3：**

**输入：**points = \[\[1,1\],\[-1,-1\],\[2,-2\]\], s = "ccd"

**输出：**0

**解释：**

任何正方形都无法只包含 `points[0]` 和 `points[1]` 中的一个点，所以合法正方形中都不包含任何点。

**提示：**

- `1 <= s.length, points.length <= 105`
- `points[i].length == 2`
- `-109 <= points[i][0], points[i][1] <= 109`
- `s.length == points.length`
- `points` 中的点坐标互不相同。
- `s` 只包含小写英文字母。

## English Statement

You are given a 2D array `points` and a string `s` where, `points[i]` represents the coordinates of point `i`, and `s[i]` represents the **tag** of point `i`.

A **valid** square is a square centered at the origin `(0, 0)`, has edges parallel to the axes, and **does not** contain two points with the same tag.

Return the **maximum** number of points contained in a **valid** square.

Note:

- A point is considered to be inside the square if it lies on or within the square's boundaries.
- The side length of the square can be zero.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/03/29/3708-tc1.png)

**Input:** points = \[\[2,2\],\[-1,-2\],\[-4,4\],\[-3,1\],\[3,-3\]\], s = "abdca"

**Output:** 2

**Explanation:**

The square of side length 4 covers two points `points[0]` and `points[1]`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/03/29/3708-tc2.png)

**Input:** points = \[\[1,1\],\[-2,-2\],\[-2,2\]\], s = "abb"

**Output:** 1

**Explanation:**

The square of side length 2 covers one point, which is `points[0]`.

**Example 3:**

**Input:** points = \[\[1,1\],\[-1,-1\],\[2,-2\]\], s = "ccd"

**Output:** 0

**Explanation:**

It's impossible to make any valid squares centered at the origin such that it covers only one point among `points[0]` and `points[1]`.

**Constraints:**

- `1 <= s.length, points.length <= 105`
- `points[i].length == 2`
- `-109 <= points[i][0], points[i][1] <= 109`
- `s.length == points.length`
- `points` consists of distinct coordinates.
- `s` consists only of lowercase English letters.

## Hints

- The smallest edge length of a square to include point `(x, y)` is `max(abs(x), abs(y)) * 2`.
- Sort the points by `max(abs(x), abs(y))` and try each edge length, check the included point tags.

## Similar Questions

- [正方形上的点之间的最大距离](https://leetcode.cn/problems/maximize-the-distance-between-points-on-a-square/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxPointsInsideSquare(self, points: List[List[int]], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPointsInsideSquare(vector<vector<int>>& points, string s) {
        
    }
};
```

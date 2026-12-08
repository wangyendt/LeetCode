---
id: "3025"
slug: "find-the-number-of-ways-to-place-people-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["geometry","array","math","enumeration","sorting"]
ac_rate: 58.824868186473466
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i/"
---

# 3025. 人员站位的方案数 I / Find the Number of Ways to Place People I

## 中文题目

给你一个 `n x 2` 的二维数组 `points` ，它表示二维平面上的一些点坐标，其中 `points[i] = [xi, yi]` 。

计算点对 `(A, B)` 的数量，其中

- `A` 在 `B` 的左上角，并且
- 它们形成的长方形中（或直线上）没有其它点（**包括边界**），除了点 `A` 和点 `B`。

返回数量。

**示例 1：**

**输入：**points = \[\[1,1\],\[2,2\],\[3,3\]\]

**输出：**0

**解释：**

![](https://assets.leetcode.com/uploads/2024/01/04/example1alicebob.png)

没有办法选择 `A` 和 `B`，使得 `A` 在 `B` 的左上角。

**示例 2：**

**输入：**points = \[\[6,2\],\[4,4\],\[2,6\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/25/t2.jpg)

- 左边的是点对 `(points[1], points[0])`，其中 `points[1]` 在 `points[0]` 的左上角，并且形成的长方形内部是空的。
- 中间的是点对 `(points[2], points[1])`，和左边的一样是合法的点对。
- 右边的是点对 `(points[2], points[0])`，其中 `points[2]` 在 `points[0]` 的左上角，但 `points[1]` 在长方形内部，所以不是一个合法的点对。

**示例 3：**

**输入：**points = \[\[3,1\],\[1,3\],\[1,1\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/25/t3.jpg)

- 左边的是点对 `(points[2], points[0])`，其中 `points[2]` 在 `points[0]` 的左上角并且在它们形成的直线上没有其它点。注意两个点形成一条线的情况是合法的。
- 中间的是点对 `(points[1], points[2])`，和左边一样也是合法的点对。
- 右边的是点对 `(points[1], points[0])`，它不是合法的点对，因为 `points[2]` 在长方形的边上。

**提示：**

- `2 <= n <= 50`
- `points[i].length == 2`
- `0 <= points[i][0], points[i][1] <= 50`
- `points[i]` 点对两两不同。

## English Statement

You are given a 2D array `points` of size `n x 2` representing integer coordinates of some points on a 2D plane, where `points[i] = [xi, yi]`.

Count the number of pairs of points `(A, B)`, where

- `A` is on the **upper left** side of `B`, and
- there are no other points in the rectangle (or line) they make (**including the border**), except for the points `A` and `B`.

Return the count.

**Example 1:**

**Input:** points = \[\[1,1\],\[2,2\],\[3,3\]\]

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/01/04/example1alicebob.png)

There is no way to choose `A` and `B` such that `A` is on the upper left side of `B`.

**Example 2:**

**Input:** points = \[\[6,2\],\[4,4\],\[2,6\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/25/t2.jpg)

- The left one is the pair `(points[1], points[0])`, where `points[1]` is on the upper left side of `points[0]` and the rectangle is empty.
- The middle one is the pair `(points[2], points[1])`, same as the left one it is a valid pair.
- The right one is the pair `(points[2], points[0])`, where `points[2]` is on the upper left side of `points[0]`, but `points[1]` is inside the rectangle so it's not a valid pair.

**Example 3:**

**Input:** points = \[\[3,1\],\[1,3\],\[1,1\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/25/t3.jpg)

- The left one is the pair `(points[2], points[0])`, where `points[2]` is on the upper left side of `points[0]` and there are no other points on the line they form. Note that it is a valid state when the two points form a line.
- The middle one is the pair `(points[1], points[2])`, it is a valid pair same as the left one.
- The right one is the pair `(points[1], points[0])`, it is not a valid pair as `points[2]` is on the border of the rectangle.

**Constraints:**

- `2 <= n <= 50`
- `points[i].length == 2`
- `0 <= points[i][0], points[i][1] <= 50`
- All `points[i]` are distinct.

## Hints

- We can enumerate all the upper-left and lower-right corners.
- If the upper-left corner is `(x1, y1)` and lower-right corner is `(x2, y2)`, check that there is no point `(x, y)` such that `x1 <= x <= x2` and `y2 <= y <= y1`.

## Similar Questions

- [矩形面积](https://leetcode.cn/problems/rectangle-area/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfPairs(vector<vector<int>>& points) {
        
    }
};
```

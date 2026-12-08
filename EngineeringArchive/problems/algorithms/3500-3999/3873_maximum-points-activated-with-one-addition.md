---
id: "3873"
slug: "maximum-points-activated-with-one-addition"
difficulty: "Hard"
category: "Algorithms"
tags: ["union-find","array","hash-table"]
ac_rate: 57.59514988211519
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-points-activated-with-one-addition/"
leetcode_com_url: "https://leetcode.com/problems/maximum-points-activated-with-one-addition/"
---

# 3873. 添加一个点后可激活的最大点数 / Maximum Points Activated with One Addition

## 中文题目

给你一个二维整数数组 `points`，其中 `points[i] = [xi, yi]` 表示第 `i` 个点的坐标。`points` 中的所有坐标都 **互不相同**。

如果一个点被 **激活**，那么所有与该点具有相同 **x** 坐标或 **y** 坐标的点也会被 **激活**。

激活会一直持续，直到没有额外的点可以被激活为止。

你可以 **额外添加** 一个不在 `points` 数组中的整数坐标点 `(x, y)` 。从这个新添加的点开始 **激活**。

返回一个整数，表示可以被激活的 **最大** 点数，包括新添加的点。

**示例 1：**

**输入：** points = \[\[1,1\],\[1,2\],\[2,2\]\]

**输出：** 4

**解释：**

添加并激活一个点，例如 `(1, 3)`，会导致以下激活：

- `(1, 3)` 与 `(1, 1)` 和 `(1, 2)` 具有相同的 `x = 1`，因此 `(1, 1)` 和 `(1, 2)` 被激活。
- `(1, 2)` 与 `(2, 2)` 具有相同的 `y = 2`，因此 `(2, 2)` 被激活。

因此，被激活的点为 `(1, 3)`, `(1, 1)`, `(1, 2)`, `(2, 2)`，总计 4 个点。可以证明这是最大激活点数。

**示例 2：**

**输入：** points = \[\[2,2\],\[1,1\],\[3,3\]\]

**输出：** 3

**解释：**

添加并激活一个点，例如 `(1, 2)`，会导致以下激活：

- `(1, 2)` 与 `(1, 1)` 具有相同的 `x = 1`，因此 `(1, 1)` 被激活。
- `(1, 2)` 与 `(2, 2)` 具有相同的 `y = 2`，因此 `(2, 2)` 被激活。

因此，被激活的点为 `(1, 2)`, `(1, 1)`, `(2, 2)`，总计 3 个点。可以证明这是最大激活点数。

**示例 3：**

**输入：** points = \[\[2,3\],\[2,2\],\[1,1\],\[4,5\]\]

**输出：** 4

**解释：**

添加并激活一个点，例如 `(2, 1)`，会导致以下激活：

- `(2, 1)` 与 `(2, 3)` 和 `(2, 2)` 具有相同的 `x = 2`，因此 `(2, 3)` 和 `(2, 2)` 被激活。
- `(2, 1)` 与 `(1, 1)` 具有相同的 `y = 1`，因此 `(1, 1)` 被激活。

因此，被激活的点为 `(2, 1)`, `(2, 3)`, `(2, 2)`, `(1, 1)`，总计 4 个点。

**提示：**

- `1 <= points.length <= 105`
- `points[i] = [xi, yi]`
- `-109 <= xi, yi <= 109`
- `points` 中的坐标均 **互不相同**。

## English Statement

You are given a 2D integer array `points`, where `points[i] = [xi, yi]` represents the coordinates of the `ith` point. All coordinates in `points` are **distinct**.

If a point is **activated**, then all points that have the **same** x-coordinate **or** y-coordinate become **activated** as well.

Activation continues until no additional points can be activated.

You may add **one additional** point at any integer coordinate `(x, y)` not already present in `points`. Activation begins by **activating** this **newly added point**.

Return an integer denoting the **maximum** number of points that can be activated, including the newly added point.

**Example 1:**

**Input:** points = \[\[1,1\],\[1,2\],\[2,2\]\]

**Output:** 4

**Explanation:**

Adding and activating a point such as `(1, 3)` causes activations:

- `(1, 3)` shares `x = 1` with `(1, 1)` and `(1, 2)` -> `(1, 1)` and `(1, 2)` become activated.
- `(1, 2)` shares `y = 2` with `(2, 2)` -> `(2, 2)` becomes activated.

Thus, the activated points are `(1, 3)`, `(1, 1)`, `(1, 2)`, `(2, 2)`, so 4 points in total. We can show this is the maximum activated.

**Example 2:**

**Input:** points = \[\[2,2\],\[1,1\],\[3,3\]\]

**Output:** 3

**Explanation:**

Adding and activating a point such as `(1, 2)` causes activations:

- `(1, 2)` shares `x = 1` with `(1, 1)` -> `(1, 1)` becomes activated.
- `(1, 2)` shares `y = 2` with `(2, 2)` -> `(2, 2)` becomes activated.

Thus, the activated points are `(1, 2)`, `(1, 1)`, `(2, 2)`, so 3 points in total. We can show this is the maximum activated.

**Example 3:**

**Input:** points = \[\[2,3\],\[2,2\],\[1,1\],\[4,5\]\]

**Output:** 4

**Explanation:**

Adding and activating a point such as `(2, 1)` causes activations:

- `(2, 1)` shares `x = 2` with `(2, 3)` and `(2, 2)` -> `(2, 3)` and `(2, 2)` become activated.
- `(2, 1)` shares `y = 1` with `(1, 1)` -> `(1, 1)` becomes activated.

Thus, the activated points are `(2, 1)`, `(2, 3)`, `(2, 2)`, `(1, 1)`, so 4 points in total.

**Constraints:**

- `1 <= points.length <= 105`
- `points[i] = [xi, yi]`
- `-109 <= xi, yi <= 109`
- `points` contains all **distinct** coordinates.

## Hints

- Use disjoint-set union (DSU).
- Build components by unioning points that share the same `x` or the same `y`.
- Each `x` maps to one component and each `y` maps to one component. Adding `(x0, y0)` connects at most two distinct components; activated = `size(A) + size(B) + 1` (if same component then `size(A) + 1`).
- Maximize by choosing the two components with largest `size`; if only one component, answer = `n + 1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxActivated(self, points: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxActivated(vector<vector<int>>& points) {
        
    }
};
```

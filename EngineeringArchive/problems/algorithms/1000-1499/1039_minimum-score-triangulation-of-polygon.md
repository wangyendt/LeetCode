---
id: "1039"
slug: "minimum-score-triangulation-of-polygon"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","polygons","triangulation"]
ac_rate: 69.81597845601436
likes: 385
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-score-triangulation-of-polygon/"
leetcode_com_url: "https://leetcode.com/problems/minimum-score-triangulation-of-polygon/"
---

# 1039. 多边形三角剖分的最低得分 / Minimum Score Triangulation of Polygon

## 中文题目

你有一个凸的 `n` 边形，其每个顶点都有一个整数值。给定一个整数数组 `values` ，其中 `values[i]` 是按 **顺时针顺序** 第 `i` 个顶点的值。

假设将多边形 **剖分** 为 `n - 2` 个三角形。对于每个三角形，该三角形的值是顶点标记的**乘积**，三角剖分的分数是进行三角剖分后所有 `n - 2` 个三角形的值之和。

返回 *多边形进行三角剖分后可以得到的最低分* 。

**示例 1：**

**![](https://assets.leetcode.com/uploads/2025/10/23/ex0-2.png)**

```
输入：values = [1,2,3]
输出：6
解释：多边形已经三角化，唯一三角形的分数为 6。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2025/10/23/ex1-2.png)

```
输入：values = [3,7,4,5]
输出：144
解释：有两种三角剖分，可能得分分别为：3*7*5 + 4*5*7 = 245，或 3*4*5 + 3*4*7 = 144。最低分数为 144。
```

**示例 3：**

**![](https://assets.leetcode.com/uploads/2025/10/23/ex2.png)**

```
输入：values = [1,3,1,4,1,5]
输出：13
解释：最低分数三角剖分的得分情况为 1*1*3 + 1*1*4 + 1*1*5 + 1*1*1 = 13。
```

**提示：**

- `n == values.length`
- `3 <= n <= 50`
- `1 <= values[i] <= 100`

## English Statement

You have a convex `n`-sided polygon where each vertex has an integer value. You are given an integer array `values` where `values[i]` is the value of the `ith` vertex in **clockwise order**.

**Polygon** **triangulation** is a process where you divide a polygon into a set of triangles and the vertices of each triangle must also be vertices of the original polygon. Note that no other shapes other than triangles are allowed in the division. This process will result in `n - 2` triangles.

You will **triangulate** the polygon. For each triangle, the *weight* of that triangle is the product of the values at its vertices. The total score of the triangulation is the sum of these *weights* over all `n - 2` triangles.

Return the *minimum possible score* that you can achieve with some **triangulation** of the polygon.

**Example 1:**

**![](https://assets.leetcode.com/uploads/2025/10/23/ex0-2.png)**

**Input:** values = \[1,2,3\]

**Output:** 6

**Explanation:** The polygon is already triangulated, and the score of the only triangle is 6.

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/10/23/ex1-2.png)

**Input:** values = \[3,7,4,5\]

**Output:** 144

**Explanation:** There are two triangulations, with possible scores: 3\*7\*5 + 4\*5\*7 = 245, or 3\*4\*5 + 3\*4\*7 = 144.  
 The minimum score is 144.

**Example 3:**

**![](https://assets.leetcode.com/uploads/2025/10/23/ex2.png)​​​​​​​**

**Input:** values = \[1,3,1,4,1,5\]

**Output:** 13

**Explanation:** The minimum score triangulation is 1\*1\*3 + 1\*1\*4 + 1\*1\*5 + 1\*1\*1 = 13.

**Constraints:**

- `n == values.length`
- `3 <= n <= 50`
- `1 <= values[i] <= 100`

## Hints

- Without loss of generality, there is a triangle that uses adjacent vertices A\[0\] and A\[N-1\] (where N = A.length). Depending on your choice K of it, this breaks down the triangulation into two subproblems A\[1:K\] and A\[K+1:N-1\].

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minScoreTriangulation(self, values: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minScoreTriangulation(vector<int>& values) {
        
    }
};
```

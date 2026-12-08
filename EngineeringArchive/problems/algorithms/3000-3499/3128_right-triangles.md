---
id: "3128"
slug: "right-triangles"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","combinatorics","counting"]
ac_rate: 68.45818541320271
likes: 72
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/right-triangles/"
leetcode_com_url: "https://leetcode.com/problems/right-triangles/"
---

# 3128. 直角三角形 / Right Triangles

## 中文题目

给你一个二维 boolean 矩阵 `grid` 。

如果 `grid` 的 3 个元素的集合中，一个元素与另一个元素在 **同一行**，并且与第三个元素在 **同一列**，则该集合是一个 **直角三角形**。3 个元素 **不必** 彼此相邻。

请你返回使用 `grid` 中的 3 个元素可以构建的 **直角三角形** 数目，且满足 3 个元素值 **都** 为 1 。

**示例 1：**

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 0 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 0 |

**输入：**grid = \[\[0,1,0\],\[0,1,1\],\[0,1,0\]\]

**输出：**2

**解释：**

有 2 个值为 1 的直角三角形。注意蓝色的那个 **没有** 组成直角三角形，因为 3 个元素在同一列。

**示例 2：**

|  |  |  |  |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 |

**输入：**grid = \[\[1,0,0,0\],\[0,1,0,1\],\[1,0,0,0\]\]

**输出：**0

**解释：**

没有值为 1 的直角三角形。注意蓝色的那个 **没有** 组成直角三角形。

**示例 3：**

|  |  |  |
| --- | --- | --- |
| 1 | 0 | 1 |
| 1 | 0 | 0 |
| 1 | 0 | 0 |

|  |  |  |
| --- | --- | --- |
| 1 | 0 | 1 |
| 1 | 0 | 0 |
| 1 | 0 | 0 |

**输入：**grid = \[\[1,0,1\],\[1,0,0\],\[1,0,0\]\]

**输出：**2

**解释：**

有两个值为 1 的直角三角形。

**提示：**

- `1 <= grid.length <= 1000`
- `1 <= grid[i].length <= 1000`
- `0 <= grid[i][j] <= 1`

## English Statement

You are given a 2D boolean matrix `grid`.

A collection of 3 elements of `grid` is a **right triangle** if one of its elements is in the **same row** with another element and in the **same column** with the third element. The 3 elements may **not** be next to each other.

Return an integer that is the number of **right triangles** that can be made with 3 elements of `grid` such that **all** of them have a value of 1.

**Example 1:**

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 0 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 0 |

|  |  |  |
| --- | --- | --- |
| 0 | 1 | 0 |
| 0 | 1 | 1 |
| 0 | 1 | 0 |

**Input:** grid = \[\[0,1,0\],\[0,1,1\],\[0,1,0\]\]

**Output:** 2

**Explanation:**

There are two right triangles with elements of the value 1. Notice that the blue ones do **not** form a right triangle because the 3 elements are in the same column.

**Example 2:**

|  |  |  |  |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 |

**Input:** grid = \[\[1,0,0,0\],\[0,1,0,1\],\[1,0,0,0\]\]

**Output:** 0

**Explanation:**

There are no right triangles with elements of the value 1. Notice that the blue ones do **not** form a right triangle.

**Example 3:**

|  |  |  |
| --- | --- | --- |
| 1 | 0 | 1 |
| 1 | 0 | 0 |
| 1 | 0 | 0 |

|  |  |  |
| --- | --- | --- |
| 1 | 0 | 1 |
| 1 | 0 | 0 |
| 1 | 0 | 0 |

**Input:** grid = \[\[1,0,1\],\[1,0,0\],\[1,0,0\]\]

**Output:** 2

**Explanation:**

There are two right triangles with elements of the value 1.

**Constraints:**

- `1 <= grid.length <= 1000`
- `1 <= grid[i].length <= 1000`
- `0 <= grid[i][j] <= 1`

## Hints

- If `grid[x][y]` is 1, it can form a right triangle with an element of `grid` with value 1 in the same row and an element of `grid` with value 1 in the same column.
- So we just need to count the number of 1s in each row and column.
- For each `x, y` with `grid[x][y] = 1` if there are `row[x]` 1s in the row `x` and `col[y]` 1s in column `y`, the answer should be added by `(row[x] - 1) * (col[y] - 1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfRightTriangles(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfRightTriangles(vector<vector<int>>& grid) {
        
    }
};
```

---
id: "3933"
slug: "largest-local-values-in-a-matrix-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 31.97850969399673
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-local-values-in-a-matrix-ii/"
leetcode_com_url: "https://leetcode.com/problems/largest-local-values-in-a-matrix-ii/"
---

# 3933. 矩阵中的局部最大值 II / Largest Local Values in a Matrix II

## 中文题目

给你一个 `n x m` 的整数矩阵 `matrix` ，所有元素均为非负整数。

一个 **非零** 单元格 `(row, col)` 会按如下方式检查其附近的单元格：

- 令 `x = matrix[row][col]` 。
- 考虑在 `(row, col)` 的 `x` 行和 `x` 列范围内的每个单元格。
- 忽略矩阵外的单元格。
- 忽略行距离和列距离都恰好等于 `x` 的 单元格。

如果单元格 `(row, col)` 是 **非零** 的，并且所有考虑的单元格中没有一个值 **大于** `x` ，那么该单元格就是一个 **局部最大值** 。

返回一个整数，表示 `matrix` 中 **局部最大值** 的数量。

**示例 1：**

**输入：** matrix = \[\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,2,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\]\]

**输出：** 1

![](https://assets.leetcode.com/uploads/2026/05/13/chatgpt-image-may-14-2026-01_53_19-am.png)​​​​​​​​​​​​​​

**解释：**

- 对于非零单元格 `(3, 3)` ，`x = matrix[3][3] = 2` 。
- 高亮的单元格是在 `(3, 3)` 的 `x` 行和 `x` 列范围内被考虑的单元格。
- 行距离和列距离都等于 `x = 2` 的四个单元格被忽略。
- 没有一个被考虑的单元格的值大于 2 ，因此 `(3, 3)` 是一个局部最大值。
- 没有其他非零单元格，所以答案是 1 。

**示例 2：**

**输入：** matrix = \[\[1,2\],\[3,4\]\]

**输出：** 1

**解释：**

只有值为 4 的单元格是局部最大值。其他每个非零单元格都考虑到了一个具有更大值的单元格。

**示例 3：**

**输入：** matrix = \[\[1,0,1\],\[0,1,0\],\[1,0,1\]\]

**输出：** 5

**解释：**

- 对于值为 1 的单元格，考虑的单元格是其自身及其在矩阵内的 4 个方向上相邻的单元格。
- 这五个值为 1 的单元格中，每一个都只考虑到值为 0 或 1 的单元格，所以这五个单元格都是局部最大值。

**示例 4：**

**输入：** matrix = \[\[1,1\],\[1,1\]\]

**输出：** 4

**解释：**

所有单元格都具有相同的值。因此，没有任何一个单元格会考虑到具有更大值的其他单元格，所以所有 4 个单元格都是局部最大值。

**提示：**

- `1 <= n == matrix.length <= 200`
- `1 <= m == matrix[i].length <= 200`
- `0 <= matrix[i][j] <= 200`

## English Statement

You are given an `n x m` integer matrix `matrix` containing non-negative integers.

A **non-zero** cell `(row, col)` checks the cells near it as follows:

- Let `x = matrix[row][col]`.
- Consider every cell within `x` rows and `x` columns of `(row, col)`.
- Ignore cells that are outside the matrix.
- Ignore the cells where both the row distance and column distance are exactly `x`.

The cell `(row, col)` is a **local maximum** if it is **non-zero** and no considered cell has a value **greater than** `x`.

Return an integer denoting the number of **local maximums** in `matrix`.

**​​​​​​​Example 1:**

**Input:** matrix = \[\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,2,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\],\[0,0,0,0,0,0,0\]\]

**Output:** 1

![](https://assets.leetcode.com/uploads/2026/05/13/chatgpt-image-may-14-2026-01_53_19-am.png)​​​​​​​​​​​​​​​​​​​​​

**Explanation:**

- For the non-zero cell `(3, 3)`, `x = matrix[3][3] = 2`.
- The highlighted cells are the considered cells within `x` rows and `x` columns of `(3, 3)`.
- The four cells with both row and column distances equal to `x = 2` are ignored.
- No considered cell has a value greater than 2, so `(3, 3)` is a local maximum.
- There are no other non-zero cells, so the answer is 1.

**Example 2:**

**Input:** matrix = \[\[1,2\],\[3,4\]\]

**Output:** 1

**Explanation:**

Only the cell with value 4 is a local maximum. Every other non-zero cell considers a cell with a greater value.

**Example 3:**

**Input:** matrix = \[\[1,0,1\],\[0,1,0\],\[1,0,1\]\]

**Output:** 5

**Explanation:**

- For a cell with value 1, the considered cells are the cell itself and its 4-directionally adjacent cells that are inside the matrix.
- Each of the five cells with value 1 only considers cells with values 0 or 1, so all five of them are local maximums.

**Example 4:**

**Input:** matrix = \[\[1,1\],\[1,1\]\]

**Output:** 4

**Explanation:**

All cells have the same value. Therefore, no cell considers another cell with a greater value, so all 4 cells are local maximums.

**Constraints:**

- `1 <= n == matrix.length <= 200`
- `1 <= m == matrix[i].length <= 200`
- `0 <= matrix[i][j] <= 200`

## Hints

- Brute forcing every centered square can be too slow: each check may scan up to `200 * 200` cells.
- Since all values are at most 200, build prefix sums by threshold: for each `v`, store how many cells have value `> v` in every prefix rectangle.
- For a cell with value `x`, query its clamped square using the prefix sum for threshold `x`. If the count of values `> x` is zero, it is a local maximum.
- Remember to subtract the ignored corner cells `(i ± x, j ± x)` from the queried count if they are inside the matrix and greater than `x`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countLocalMaximums(self, matrix: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countLocalMaximums(vector<vector<int>>& matrix) {
        
    }
};
```

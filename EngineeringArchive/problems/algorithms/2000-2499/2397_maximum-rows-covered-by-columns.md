---
id: "2397"
slug: "maximum-rows-covered-by-columns"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","backtracking","enumeration","matrix"]
ac_rate: 69.71535941903868
likes: 150
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-rows-covered-by-columns/"
leetcode_com_url: "https://leetcode.com/problems/maximum-rows-covered-by-columns/"
---

# 2397. 被列覆盖的最多行数 / Maximum Rows Covered by Columns

## 中文题目

给你一个下标从 **0** 开始、大小为 `m x n` 的二进制矩阵 `matrix` ；另给你一个整数 `numSelect`，表示你必须从 `matrix` 中选择的 **不同** 列的数量。

如果一行中所有的 `1` 都被你选中的列所覆盖，则认为这一行被 **覆盖** 了。

**形式上**，假设 `s = {c1, c2, ...., cnumSelect}` 是你选择的列的集合。对于矩阵中的某一行 `row` ，如果满足下述条件，则认为这一行被集合 `s` **覆盖**：

- 对于满足 `matrix[row][col] == 1` 的每个单元格 `matrix[row][col]`（`0 <= col <= n - 1`），`col` 均存在于 `s` 中，或者
- `row` 中 **不存在** 值为 `1` 的单元格。

你需要从矩阵中选出 `numSelect` 个列，使集合覆盖的行数最大化。

返回一个整数，表示可以由 `numSelect` 列构成的集合 **覆盖** 的 **最大行数** 。

**示例 1：**

**![](https://assets.leetcode.com/uploads/2022/07/14/rowscovered.png)**

```
输入：matrix = [[0,0,0],[1,0,1],[0,1,1],[0,0,1]], numSelect = 2
输出：3
解释：
图示中显示了一种覆盖 3 行的可行办法。
选择 s = {0, 2} 。
- 第 0 行被覆盖，因为其中没有出现 1 。
- 第 1 行被覆盖，因为值为 1 的两列（即 0 和 2）均存在于 s 中。
- 第 2 行未被覆盖，因为 matrix[2][1] == 1 但是 1 未存在于 s 中。
- 第 3 行被覆盖，因为 matrix[2][2] == 1 且 2 存在于 s 中。
因此，可以覆盖 3 行。
另外 s = {1, 2} 也可以覆盖 3 行，但可以证明无法覆盖更多行。
```

**示例 2：**

**![](https://assets.leetcode.com/uploads/2022/07/14/rowscovered2.png)**

```
输入：matrix = [[1],[0]], numSelect = 1
输出：2
解释：
选择唯一的一列，两行都被覆盖了，因为整个矩阵都被覆盖了。
所以我们返回 2 。
```

**提示：**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 12`
- `matrix[i][j]` 要么是 `0` 要么是 `1`
- `1 <= numSelect <= n`

## English Statement

You are given an `m x n` binary matrix `matrix` and an integer `numSelect`.

Your goal is to select exactly `numSelect` **distinct** columns from `matrix` such that you cover as many rows as possible.

A row is considered **covered** if all the `1`'s in that row are also part of a column that you have selected. If a row does not have any `1`s, it is also considered covered.

More formally, let us consider `selected = {c1, c2, ...., cnumSelect}` as the set of columns selected by you. A row `i` is **covered** by `selected` if:

- For each cell where `matrix[i][j] == 1`, the column `j` is in `selected`.
- Or, no cell in row `i` has a value of `1`.

Return the **maximum** number of rows that can be **covered** by a set of `numSelect` columns.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/07/14/rowscovered.png)

**Input:** matrix = \[\[0,0,0\],\[1,0,1\],\[0,1,1\],\[0,0,1\]\], numSelect = 2

**Output:** 3

**Explanation:**

One possible way to cover 3 rows is shown in the diagram above.  
 We choose s = {0, 2}.  
 - Row 0 is covered because it has no occurrences of 1.  
 - Row 1 is covered because the columns with value 1, i.e. 0 and 2 are present in s.  
 - Row 2 is not covered because matrix\[2\]\[1\] == 1 but 1 is not present in s.  
 - Row 3 is covered because matrix\[2\]\[2\] == 1 and 2 is present in s.  
 Thus, we can cover three rows.  
 Note that s = {1, 2} will also cover 3 rows, but it can be shown that no more than three rows can be covered.

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/07/14/rowscovered2.png)

**Input:** matrix = \[\[1\],\[0\]\], numSelect = 1

**Output:** 2

**Explanation:**

Selecting the only column will result in both rows being covered since the entire matrix is selected.

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 12`
- `matrix[i][j]` is either `0` or `1`.
- `1 <= numSelect <= n`

## Hints

- Try a brute-force approach.
- Iterate through all possible sets of exactly `cols` columns.
- For each valid set, check how many rows are covered, and return the maximum.

## Similar Questions

- [火柴拼正方形](https://leetcode.cn/problems/matchsticks-to-square/) (Medium)
- [划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) (Medium)
- [最短超级串](https://leetcode.cn/problems/find-the-shortest-superstring/) (Hard)
- [最小的必要团队](https://leetcode.cn/problems/smallest-sufficient-team/) (Hard)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumRows(self, matrix: List[List[int]], numSelect: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumRows(vector<vector<int>>& matrix, int numSelect) {
        
    }
};
```

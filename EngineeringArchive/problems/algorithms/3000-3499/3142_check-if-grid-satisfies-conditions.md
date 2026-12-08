---
id: "3142"
slug: "check-if-grid-satisfies-conditions"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix"]
ac_rate: 72.17711938415758
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-grid-satisfies-conditions/"
leetcode_com_url: "https://leetcode.com/problems/check-if-grid-satisfies-conditions/"
---

# 3142. 判断矩阵是否满足条件 / Check if Grid Satisfies Conditions

## 中文题目

给你一个大小为 `m x n` 的二维矩阵 `grid` 。你需要判断每一个格子 `grid[i][j]` 是否满足：

- 如果它下面的格子存在，那么它需要等于它下面的格子，也就是 `grid[i][j] == grid[i + 1][j]` 。
- 如果它右边的格子存在，那么它需要不等于它右边的格子，也就是 `grid[i][j] != grid[i][j + 1]` 。

如果 **所有** 格子都满足以上条件，那么返回 `true` ，否则返回 `false` 。

**示例 1：**

**输入：**grid = \[\[1,0,2\],\[1,0,2\]\]

**输出：**true

**解释：**

**![](https://assets.leetcode.com/uploads/2024/04/15/examplechanged.png)**

网格图中所有格子都符合条件。

**示例 2：**

**输入：**grid = \[\[1,1,1\],\[0,0,0\]\]

**输出：**false

**解释：**

**![](https://assets.leetcode.com/uploads/2024/03/27/example21.png)**

同一行中的格子值都相等。

**示例 3：**

**输入：**grid = \[\[1\],\[2\],\[3\]\]

**输出：**false

**解释：**

![](https://assets.leetcode.com/uploads/2024/03/31/changed.png)

同一列中的格子值不相等。

**提示：**

- `1 <= n, m <= 10`
- `0 <= grid[i][j] <= 9`

## English Statement

You are given a 2D matrix `grid` of size `m x n`. You need to check if each cell `grid[i][j]` is:

- Equal to the cell below it, i.e. `grid[i][j] == grid[i + 1][j]` (if it exists).
- Different from the cell to its right, i.e. `grid[i][j] != grid[i][j + 1]` (if it exists).

Return `true` if **all** the cells satisfy these conditions, otherwise, return `false`.

**Example 1:**

**Input:** grid = \[\[1,0,2\],\[1,0,2\]\]

**Output:** true

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/04/15/examplechanged.png)**

All the cells in the grid satisfy the conditions.

**Example 2:**

**Input:** grid = \[\[1,1,1\],\[0,0,0\]\]

**Output:** false

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/03/27/example21.png)**

All cells in the first row are equal.

**Example 3:**

**Input:** grid = \[\[1\],\[2\],\[3\]\]

**Output:** false

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/03/31/changed.png)

Cells in the first column have different values.

**Constraints:**

- `1 <= n, m <= 10`
- `0 <= grid[i][j] <= 9`

## Hints

- Check if each column has same value in each cell.
- If the previous condition is satisfied, we can simply check the first cells in adjacent columns.

## Similar Questions

- [分发糖果](https://leetcode.cn/problems/candy/) (Hard)
- [分糖果](https://leetcode.cn/problems/distribute-candies/) (Easy)
- [打折购买糖果的最小开销](https://leetcode.cn/problems/minimum-cost-of-buying-candies-with-discount/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def satisfiesConditions(self, grid: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool satisfiesConditions(vector<vector<int>>& grid) {
        
    }
};
```

---
id: "3122"
slug: "minimum-number-of-operations-to-satisfy-conditions"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 49.043660721491406
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-satisfy-conditions/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-satisfy-conditions/"
---

# 3122. 使矩阵满足条件的最少操作次数 / Minimum Number of Operations to Satisfy Conditions

## 中文题目

给你一个大小为 `m x n` 的二维矩形 `grid` 。每次 **操作** 中，你可以将 **任一** 格子的值修改为 **任意** 非负整数。完成所有操作后，你需要确保每个格子 `grid[i][j]` 的值满足：

- 如果下面相邻格子存在的话，它们的值相等，也就是 `grid[i][j] == grid[i + 1][j]`（如果存在）。
- 如果右边相邻格子存在的话，它们的值不相等，也就是 `grid[i][j] != grid[i][j + 1]`（如果存在）。

请你返回需要的 **最少** 操作数目。

**示例 1：**

**输入：**grid = \[\[1,0,2\],\[1,0,2\]\]

**输出：**0

**解释：**

**![](https://assets.leetcode.com/uploads/2024/04/15/examplechanged.png)**

矩阵中所有格子已经满足要求。

**示例 2：**

**输入：**grid = \[\[1,1,1\],\[0,0,0\]\]

**输出：**3

**解释：**

**![](https://assets.leetcode.com/uploads/2024/03/27/example21.png)**

将矩阵变成 `[[1,0,1],[1,0,1]]` ，它满足所有要求，需要 3 次操作：

- 将 `grid[1][0]` 变为 1 。
- 将 `grid[0][1]` 变为 0 。
- 将 `grid[1][2]` 变为 1 。

**示例 3：**

**输入：**grid = \[\[1\],\[2\],\[3\]\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/03/31/changed.png)

这个矩阵只有一列，我们可以通过 2 次操作将所有格子里的值变为 1 。

**提示：**

- `1 <= n, m <= 1000`
- `0 <= grid[i][j] <= 9`

## English Statement

You are given a 2D matrix `grid` of size `m x n`. In one **operation**, you can change the value of **any** cell to **any** non-negative number. You need to perform some **operations** such that each cell `grid[i][j]` is:

- Equal to the cell below it, i.e. `grid[i][j] == grid[i + 1][j]` (if it exists).
- Different from the cell to its right, i.e. `grid[i][j] != grid[i][j + 1]` (if it exists).

Return the **minimum** number of operations needed.

**Example 1:**

**Input:** grid = \[\[1,0,2\],\[1,0,2\]\]

**Output:** 0

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/04/15/examplechanged.png)**

All the cells in the matrix already satisfy the properties.

**Example 2:**

**Input:** grid = \[\[1,1,1\],\[0,0,0\]\]

**Output:** 3

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/03/27/example21.png)**

The matrix becomes `[[1,0,1],[1,0,1]]` which satisfies the properties, by doing these 3 operations:

- Change `grid[1][0]` to 1.
- Change `grid[0][1]` to 0.
- Change `grid[1][2]` to 1.

**Example 3:**

**Input:** grid = \[\[1\],\[2\],\[3\]\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/03/31/changed.png)

There is a single column. We can change the value to 1 in each cell using 2 operations.

**Constraints:**

- `1 <= n, m <= 1000`
- `0 <= grid[i][j] <= 9`

## Hints

_No hints available._

## Similar Questions

- [分发糖果](https://leetcode.cn/problems/candy/) (Hard)
- [分糖果](https://leetcode.cn/problems/distribute-candies/) (Easy)
- [打折购买糖果的最小开销](https://leetcode.cn/problems/minimum-cost-of-buying-candies-with-discount/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperations(vector<vector<int>>& grid) {
        
    }
};
```

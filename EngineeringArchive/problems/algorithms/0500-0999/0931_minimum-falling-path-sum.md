---
id: "931"
slug: "minimum-falling-path-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 67.67656149763808
likes: 468
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-falling-path-sum/"
leetcode_com_url: "https://leetcode.com/problems/minimum-falling-path-sum/"
---

# 931. 下降路径最小和 / Minimum Falling Path Sum

## 中文题目

给你一个 `n x n` 的 **方形** 整数数组 `matrix` ，请你找出并返回通过 `matrix` 的**下降路径** 的 **最小和** 。

**下降路径** 可以从第一行中的任何元素开始，并从每一行中选择一个元素。在下一行选择的元素和当前行所选元素最多相隔一列（即位于正下方或者沿对角线向左或者向右的第一个元素）。具体来说，位置 `(row, col)` 的下一个元素应当是 `(row + 1, col - 1)`、`(row + 1, col)` 或者 `(row + 1, col + 1)` 。

**示例 1：**

![](https://pic.leetcode.cn/1729566253-aneDag-image.png)

```
输入：matrix = [[2,1,3],[6,5,4],[7,8,9]]
输出：13
解释：如图所示，为和最小的两条下降路径
```

**示例 2：**

![](https://pic.leetcode.cn/1729566282-dtXwRd-image.png)

```
输入：matrix = [[-19,57],[-40,-5]]
输出：-59
解释：如图所示，为和最小的下降路径
```

**提示：**

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 100`
- `-100 <= matrix[i][j] <= 100`

## English Statement

Given an `n x n` array of integers `matrix`, return *the **minimum sum** of any **falling path** through* `matrix`.

A **falling path** starts at any element in the first row and chooses the element in the next row that is either directly below or diagonally left/right. Specifically, the next element from position `(row, col)` will be `(row + 1, col - 1)`, `(row + 1, col)`, or `(row + 1, col + 1)`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/11/03/failing1-grid.jpg)

```
Input: matrix = [[2,1,3],[6,5,4],[7,8,9]]
Output: 13
Explanation: There are two falling paths with a minimum sum as shown.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/11/03/failing2-grid.jpg)

```
Input: matrix = [[-19,57],[-40,-5]]
Output: -59
Explanation: The falling path with a minimum sum is shown.
```

**Constraints:**

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 100`
- `-100 <= matrix[i][j] <= 100`

## Hints

_No hints available._

## Similar Questions

- [下降路径最小和  II](https://leetcode.cn/problems/minimum-falling-path-sum-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFallingPathSum(vector<vector<int>>& matrix) {
        
    }
};
```

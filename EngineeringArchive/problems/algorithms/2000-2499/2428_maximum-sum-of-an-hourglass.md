---
id: "2428"
slug: "maximum-sum-of-an-hourglass"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 75.44219080789456
likes: 20
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-sum-of-an-hourglass/"
leetcode_com_url: "https://leetcode.com/problems/maximum-sum-of-an-hourglass/"
---

# 2428. 沙漏的最大总和 / Maximum Sum of an Hourglass

## 中文题目

给你一个大小为 `m x n` 的整数矩阵 `grid` 。

按以下形式将矩阵的一部分定义为一个 **沙漏** ：

![](https://assets.leetcode.com/uploads/2022/08/21/img.jpg)

返回沙漏中元素的 **最大** 总和。

**注意：**沙漏无法旋转且必须整个包含在矩阵中。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/08/21/1.jpg)

```
输入：grid = [[6,2,1,3],[4,2,1,5],[9,2,8,7],[4,1,2,9]]
输出：30
解释：上图中的单元格表示元素总和最大的沙漏：6 + 2 + 1 + 2 + 9 + 2 + 8 = 30 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/08/21/2.jpg)

```
输入：grid = [[1,2,3],[4,5,6],[7,8,9]]
输出：35
解释：上图中的单元格表示元素总和最大的沙漏：1 + 2 + 3 + 5 + 7 + 8 + 9 = 35 。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `3 <= m, n <= 150`
- `0 <= grid[i][j] <= 106`

## English Statement

You are given an `m x n` integer matrix `grid`.

We define an **hourglass** as a part of the matrix with the following form:

![](https://assets.leetcode.com/uploads/2022/08/21/img.jpg)

Return *the **maximum** sum of the elements of an hourglass*.

**Note** that an hourglass cannot be rotated and must be entirely contained within the matrix.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/08/21/1.jpg)

```
Input: grid = [[6,2,1,3],[4,2,1,5],[9,2,8,7],[4,1,2,9]]
Output: 30
Explanation: The cells shown above represent the hourglass with the maximum sum: 6 + 2 + 1 + 2 + 9 + 2 + 8 = 30.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/08/21/2.jpg)

```
Input: grid = [[1,2,3],[4,5,6],[7,8,9]]
Output: 35
Explanation: There is only one hourglass in the matrix, with the sum: 1 + 2 + 3 + 5 + 7 + 8 + 9 = 35.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `3 <= m, n <= 150`
- `0 <= grid[i][j] <= 106`

## Hints

- Each 3x3 submatrix has exactly one hourglass.
- Find the sum of each hourglass in the matrix and return the largest of these values.

## Similar Questions

- [矩阵区域和](https://leetcode.cn/problems/matrix-block-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSum(vector<vector<int>>& grid) {
        
    }
};
```

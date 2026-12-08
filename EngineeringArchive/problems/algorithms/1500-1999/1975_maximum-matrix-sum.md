---
id: "1975"
slug: "maximum-matrix-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","matrix"]
ac_rate: 53.380704508524055
likes: 68
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-matrix-sum/"
leetcode_com_url: "https://leetcode.com/problems/maximum-matrix-sum/"
---

# 1975. 最大方阵和 / Maximum Matrix Sum

## 中文题目

给你一个 `n x n` 的整数方阵 `matrix` 。你可以执行以下操作 **任意次** ：

- 选择 `matrix` 中 **相邻** 两个元素，并将它们都 **乘以** `-1` 。

如果两个元素有 **公共边** ，那么它们就是 **相邻** 的。

你的目的是 **最大化** 方阵元素的和。请你在执行以上操作之后，返回方阵的 **最大** 和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/07/16/pc79-q2ex1.png)

```
输入：matrix = [[1,-1],[-1,1]]
输出：4
解释：我们可以执行以下操作使和等于 4 ：
- 将第一行的 2 个元素乘以 -1 。
- 将第一列的 2 个元素乘以 -1 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/07/16/pc79-q2ex2.png)

```
输入：matrix = [[1,2,3],[-1,-2,-3],[1,2,3]]
输出：16
解释：我们可以执行以下操作使和等于 16 ：
- 将第二行的最后 2 个元素乘以 -1 。
```

**提示：**

- `n == matrix.length == matrix[i].length`
- `2 <= n <= 250`
- `-105 <= matrix[i][j] <= 105`

## English Statement

You are given an `n x n` integer `matrix`. You can do the following operation **any** number of times:

- Choose any two **adjacent** elements of `matrix` and **multiply** each of them by `-1`.

Two elements are considered **adjacent** if and only if they share a **border**.

Your goal is to **maximize** the summation of the matrix's elements. Return *the **maximum** sum of the matrix's elements using the operation mentioned above.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/07/16/pc79-q2ex1.png)

```
Input: matrix = [[1,-1],[-1,1]]
Output: 4
Explanation: We can follow the following steps to reach sum equals 4:
- Multiply the 2 elements in the first row by -1.
- Multiply the 2 elements in the first column by -1.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/07/16/pc79-q2ex2.png)

```
Input: matrix = [[1,2,3],[-1,-2,-3],[1,2,3]]
Output: 16
Explanation: We can follow the following step to reach sum equals 16:
- Multiply the 2 last elements in the second row by -1.
```

**Constraints:**

- `n == matrix.length == matrix[i].length`
- `2 <= n <= 250`
- `-105 <= matrix[i][j] <= 105`

## Hints

- Try to use the operation so that each row has only one negative number.
- If you have only one negative element you cannot convert it to positive.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxMatrixSum(vector<vector<int>>& matrix) {
        
    }
};
```

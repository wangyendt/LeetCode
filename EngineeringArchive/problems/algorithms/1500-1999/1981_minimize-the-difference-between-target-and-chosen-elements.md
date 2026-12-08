---
id: "1981"
slug: "minimize-the-difference-between-target-and-chosen-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 39.30117587911627
likes: 97
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-difference-between-target-and-chosen-elements/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-difference-between-target-and-chosen-elements/"
---

# 1981. 最小化目标值与所选元素的差 / Minimize the Difference Between Target and Chosen Elements

## 中文题目

给你一个大小为 `m x n` 的整数矩阵 `mat` 和一个整数 `target` 。

从矩阵的 **每一行** 中选择一个整数，你的目标是 **最小化** 所有选中元素之 **和** 与目标值 `target` 的 **绝对差** 。

返回 **最小的绝对差** 。

`a` 和 `b` 两数字的 **绝对差** 是 `a - b` 的绝对值。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1.png)

```
输入：mat = [[1,2,3],[4,5,6],[7,8,9]], target = 13
输出：0
解释：一种可能的最优选择方案是：
- 第一行选出 1
- 第二行选出 5
- 第三行选出 7
所选元素的和是 13 ，等于目标值，所以绝对差是 0 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1-1.png)

```
输入：mat = [[1],[2],[3]], target = 100
输出：94
解释：唯一一种选择方案是：
- 第一行选出 1
- 第二行选出 2
- 第三行选出 3
所选元素的和是 6 ，绝对差是 94 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1-3.png)

```
输入：mat = [[1,2,9,8,7]], target = 6
输出：1
解释：最优的选择方案是选出第一行的 7 。
绝对差是 1 。
```

**提示：**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 70`
- `1 <= mat[i][j] <= 70`
- `1 <= target <= 800`

## English Statement

You are given an `m x n` integer matrix `mat` and an integer `target`.

Choose one integer from **each row** in the matrix such that the **absolute difference** between `target` and the **sum** of the chosen elements is **minimized**.

Return *the **minimum absolute difference***.

The **absolute difference** between two numbers `a` and `b` is the absolute value of `a - b`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1.png)

```
Input: mat = [[1,2,3],[4,5,6],[7,8,9]], target = 13
Output: 0
Explanation: One possible choice is to:
- Choose 1 from the first row.
- Choose 5 from the second row.
- Choose 7 from the third row.
The sum of the chosen elements is 13, which equals the target, so the absolute difference is 0.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1-1.png)

```
Input: mat = [[1],[2],[3]], target = 100
Output: 94
Explanation: The best possible choice is to:
- Choose 1 from the first row.
- Choose 2 from the second row.
- Choose 3 from the third row.
The sum of the chosen elements is 6, and the absolute difference is 94.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/08/03/matrix1-3.png)

```
Input: mat = [[1,2,9,8,7]], target = 6
Output: 1
Explanation: The best choice is to choose 7 from the first row.
The absolute difference is 1.
```

**Constraints:**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 70`
- `1 <= mat[i][j] <= 70`
- `1 <= target <= 800`

## Hints

- The sum of chosen elements will not be too large. Consider using a hash set to record all possible sums while iterating each row.
- Instead of keeping track of all possible sums, since in each row, we are adding positive numbers, only keep those that can be a candidate, not exceeding the target by too much.

## Similar Questions

- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [最接近目标值的子序列和](https://leetcode.cn/problems/closest-subsequence-sum/) (Hard)
- [扣分后的最大得分](https://leetcode.cn/problems/maximum-number-of-points-with-cost/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimizeTheDifference(self, mat: list[list[int]], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeTheDifference(vector<vector<int>>& mat, int target) {
        
    }
};
```

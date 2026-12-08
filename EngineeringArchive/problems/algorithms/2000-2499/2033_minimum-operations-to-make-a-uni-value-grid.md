---
id: "2033"
slug: "minimum-operations-to-make-a-uni-value-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","matrix","sorting"]
ac_rate: 56.754731122353384
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-a-uni-value-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/"
---

# 2033. 获取单值网格的最小操作数 / Minimum Operations to Make a Uni-Value Grid

## 中文题目

给你一个大小为 `m x n` 的二维整数网格 `grid` 和一个整数 `x` 。

每一次操作，你可以对 `grid` 中的任一元素 **加** `x` 或 **减** `x` 。

**单值网格** 是全部元素都相等的网格。

返回使网格化为 **单值** 网格所需的 **最小** 操作数。如果不能，返回 -1 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt.png)

```
输入：grid = [[2,4],[6,8]], x = 2
输出：4
解释：可以执行下述操作使所有元素都等于 4 ： 
- 2 加 x 一次。
- 6 减 x 一次。
- 8 减 x 两次。
共计 4 次操作。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-1.png)

```
输入：grid = [[1,5],[2,3]], x = 1
输出：5
解释：可以使所有元素都等于 3 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-2.png)

```
输入：grid = [[1,2],[3,4]], x = 2
输出：-1
解释：无法使所有元素相等。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `1 <= x, grid[i][j] <= 104`

## English Statement

You are given a 2D integer `grid` of size `m x n` and an integer `x`.

In one operation, you can **add** `x` to or **subtract** `x` from any element in the `grid`.

A **uni-value grid** is a grid where all the elements of it are equal.

Return the **minimum** number of operations to make the grid **uni-value**. If it is not possible, return -1.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt.png)

```
Input: grid = [[2,4],[6,8]], x = 2
Output: 4
Explanation: We can make every element equal to 4 by doing the following: 
- Add x to 2 once.
- Subtract x from 6 once.
- Subtract x from 8 twice.
A total of 4 operations were used.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-1.png)

```
Input: grid = [[1,5],[2,3]], x = 1
Output: 5
Explanation: We can make every element equal to 3.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/09/21/gridtxt-2.png)

```
Input: grid = [[1,2],[3,4]], x = 2
Output: -1
Explanation: It is impossible to make every element equal.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 105`
- `1 <= x, grid[i][j] <= 104`

## Hints

- Is it possible to make two integers a and b equal if they have different remainders dividing by x?
- If it is possible, which number should you select to minimize the number of operations?
- What if the elements are sorted?

## Similar Questions

- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, grid: list[list[int]], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<vector<int>>& grid, int x) {
        
    }
};
```

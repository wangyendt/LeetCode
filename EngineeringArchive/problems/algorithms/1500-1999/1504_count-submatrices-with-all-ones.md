---
id: "1504"
slug: "count-submatrices-with-all-ones"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","dynamic-programming","matrix","monotonic-stack"]
ac_rate: 69.82743043006866
likes: 281
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-submatrices-with-all-ones/"
leetcode_com_url: "https://leetcode.com/problems/count-submatrices-with-all-ones/"
---

# 1504. 统计全 1 子矩形 / Count Submatrices With All Ones

## 中文题目

给你一个 `m x n` 的二进制矩阵 `mat` ，请你返回有多少个 **子矩形** 的元素全部都是 1 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/10/27/ones1-grid.jpg)

```
输入：mat = [[1,0,1],[1,1,0],[1,1,0]]
输出：13
解释：
有 6 个 1x1 的矩形。
有 2 个 1x2 的矩形。
有 3 个 2x1 的矩形。
有 1 个 2x2 的矩形。
有 1 个 3x1 的矩形。
矩形数目总共 = 6 + 2 + 3 + 1 + 1 = 13 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/10/27/ones2-grid.jpg)

```
输入：mat = [[0,1,1,0],[0,1,1,1],[1,1,1,0]]
输出：24
解释：
有 8 个 1x1 的子矩形。
有 5 个 1x2 的子矩形。
有 2 个 1x3 的子矩形。
有 4 个 2x1 的子矩形。
有 2 个 2x2 的子矩形。
有 2 个 3x1 的子矩形。
有 1 个 3x2 的子矩形。
矩形数目总共 = 8 + 5 + 2 + 4 + 2 + 2 + 1 = 24 。

```

**提示：**

- `1 <= m, n <= 150`
- `mat[i][j]` 仅包含 `0` 或 `1`

## English Statement

Given an `m x n` binary matrix `mat`, *return the number of **submatrices** that have all ones*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/10/27/ones1-grid.jpg)

```
Input: mat = [[1,0,1],[1,1,0],[1,1,0]]
Output: 13
Explanation: 
There are 6 rectangles of side 1x1.
There are 2 rectangles of side 1x2.
There are 3 rectangles of side 2x1.
There is 1 rectangle of side 2x2. 
There is 1 rectangle of side 3x1.
Total number of rectangles = 6 + 2 + 3 + 1 + 1 = 13.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/10/27/ones2-grid.jpg)

```
Input: mat = [[0,1,1,0],[0,1,1,1],[1,1,1,0]]
Output: 24
Explanation: 
There are 8 rectangles of side 1x1.
There are 5 rectangles of side 1x2.
There are 2 rectangles of side 1x3. 
There are 4 rectangles of side 2x1.
There are 2 rectangles of side 2x2. 
There are 2 rectangles of side 3x1. 
There is 1 rectangle of side 3x2. 
Total number of rectangles = 8 + 5 + 2 + 4 + 2 + 2 + 1 = 24.
```

**Constraints:**

- `1 <= m, n <= 150`
- `mat[i][j]` is either `0` or `1`.

## Hints

- For each row i, create an array nums where: if mat\[i\]\[j\] == 0 then nums\[j\] = 0 else nums\[j\] = nums\[j-1\] +1.
- In the row i, number of rectangles between column j and k(inclusive) and ends in row i, is equal to SUM(min(nums\[j, .. idx\])) where idx go from j to k. Expected solution is O(n^3).

## Similar Questions

- [统计 X 和 Y 频数相等的子矩阵数量](https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numSubmat(self, mat: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSubmat(vector<vector<int>>& mat) {
        
    }
};
```

---
id: "1314"
slug: "matrix-block-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 72.93834787034275
likes: 238
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/matrix-block-sum/"
leetcode_com_url: "https://leetcode.com/problems/matrix-block-sum/"
---

# 1314. 矩阵区域和 / Matrix Block Sum

## 中文题目

给你一个 `m x n` 的矩阵 `mat` 和一个整数 `k` ，请你返回一个矩阵 `answer` ，其中每个 `answer[i][j]` 是所有满足下述条件的元素 `mat[r][c]` 的和：

- ` i - k <= r <= i + k,  `
- `j - k <= c <= j + k` 且
- `(r, c)` 在矩阵内。

**示例 1：**

```
输入：mat = [[1,2,3],[4,5,6],[7,8,9]], k = 1
输出：[[12,21,16],[27,45,33],[24,39,28]]
```

**示例 2：**

```
输入：mat = [[1,2,3],[4,5,6],[7,8,9]], k = 2
输出：[[45,45,45],[45,45,45],[45,45,45]]
```

**提示：**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n, k <= 100`
- `1 <= mat[i][j] <= 100`

## English Statement

Given a `m x n` matrix `mat` and an integer `k`, return *a matrix* `answer` *where each* `answer[i][j]` *is the sum of all elements* `mat[r][c]` *for*:

- `i - k <= r <= i + k,`
- `j - k <= c <= j + k`, and
- `(r, c)` is a valid position in the matrix.

**Example 1:**

```
Input: mat = [[1,2,3],[4,5,6],[7,8,9]], k = 1
Output: [[12,21,16],[27,45,33],[24,39,28]]
```

**Example 2:**

```
Input: mat = [[1,2,3],[4,5,6],[7,8,9]], k = 2
Output: [[45,45,45],[45,45,45],[45,45,45]]
```

**Constraints:**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n, k <= 100`
- `1 <= mat[i][j] <= 100`

## Hints

- How to calculate the required sum for a cell (i,j) fast ?
- Use the concept of cumulative sum array.
- Create a cumulative sum matrix where dp\[i\]\[j\] is the sum of all cells in the rectangle from (0,0) to (i,j), use inclusion-exclusion idea.

## Similar Questions

- [用邮票贴满网格图](https://leetcode.cn/problems/stamping-the-grid/) (Hard)
- [沙漏的最大总和](https://leetcode.cn/problems/maximum-sum-of-an-hourglass/) (Medium)
- [设计相邻元素求和服务](https://leetcode.cn/problems/design-neighbor-sum-service/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> matrixBlockSum(vector<vector<int>>& mat, int k) {
        
    }
};
```

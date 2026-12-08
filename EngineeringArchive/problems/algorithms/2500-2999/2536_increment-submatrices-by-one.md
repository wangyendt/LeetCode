---
id: "2536"
slug: "increment-submatrices-by-one"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 73.52529875413171
likes: 84
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/increment-submatrices-by-one/"
leetcode_com_url: "https://leetcode.com/problems/increment-submatrices-by-one/"
---

# 2536. 子矩阵元素加 1 / Increment Submatrices by One

## 中文题目

给你一个正整数 `n` ，表示最初有一个 `n x n` 、下标从 **0** 开始的整数矩阵 `mat` ，矩阵中填满了 0 。

另给你一个二维整数数组 `query` 。针对每个查询 `query[i] = [row1i, col1i, row2i, col2i]` ，请你执行下述操作：

- 找出 **左上角** 为 `(row1i, col1i)` 且 **右下角** 为 `(row2i, col2i)` 的子矩阵，将子矩阵中的 **每个元素** 加 `1` 。也就是给所有满足 `row1i <= x <= row2i` 和 `col1i <= y <= col2i` 的 `mat[x][y]` 加 `1` 。

返回执行完所有操作后得到的矩阵 `mat` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/11/24/p2example11.png)

```
输入：n = 3, queries = [[1,1,2,2],[0,0,1,1]]
输出：[[1,1,0],[1,2,1],[0,1,1]]
解释：上图所展示的分别是：初始矩阵、执行完第一个操作后的矩阵、执行完第二个操作后的矩阵。
- 第一个操作：将左上角为 (1, 1) 且右下角为 (2, 2) 的子矩阵中的每个元素加 1 。 
- 第二个操作：将左上角为 (0, 0) 且右下角为 (1, 1) 的子矩阵中的每个元素加 1 。 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/11/24/p2example22.png)

```
输入：n = 2, queries = [[0,0,1,1]]
输出：[[1,1],[1,1]]
解释：上图所展示的分别是：初始矩阵、执行完第一个操作后的矩阵。 
- 第一个操作：将矩阵中的每个元素加 1 。
```

**提示：**

- `1 <= n <= 500`
- `1 <= queries.length <= 104`
- `0 <= row1i <= row2i < n`
- `0 <= col1i <= col2i < n`

## English Statement

You are given a positive integer `n`, indicating that we initially have an `n x n` **0-indexed** integer matrix `mat` filled with zeroes.

You are also given a 2D integer array `query`. For each `query[i] = [row1i, col1i, row2i, col2i]`, you should do the following operation:

- Add `1` to **every element** in the submatrix with the **top left** corner `(row1i, col1i)` and the **bottom right** corner `(row2i, col2i)`. That is, add `1` to `mat[x][y]` for all `row1i <= x <= row2i` and `col1i <= y <= col2i`.

Return *the matrix* `mat` *after performing every query.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/11/24/p2example11.png)

```
Input: n = 3, queries = [[1,1,2,2],[0,0,1,1]]
Output: [[1,1,0],[1,2,1],[0,1,1]]
Explanation: The diagram above shows the initial matrix, the matrix after the first query, and the matrix after the second query.
- In the first query, we add 1 to every element in the submatrix with the top left corner (1, 1) and bottom right corner (2, 2).
- In the second query, we add 1 to every element in the submatrix with the top left corner (0, 0) and bottom right corner (1, 1).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/11/24/p2example22.png)

```
Input: n = 2, queries = [[0,0,1,1]]
Output: [[1,1],[1,1]]
Explanation: The diagram above shows the initial matrix and the matrix after the first query.
- In the first query we add 1 to every element in the matrix.
```

**Constraints:**

- `1 <= n <= 500`
- `1 <= queries.length <= 104`
- `0 <= row1i <= row2i < n`
- `0 <= col1i <= col2i < n`

## Hints

- Imagine each row as a separate array. Instead of updating the whole submatrix together, we can use prefix sum to update each row separately.
- For each query, iterate over the rows i in the range \[row1, row2\] and add 1 to prefix sum S\[i\]\[col1\], and subtract 1 from S\[i\]\[col2 + 1\].
- After doing this operation for all the queries, update each row separately with S\[i\]\[j\] = S\[i\]\[j\] + S\[i\]\[j - 1\].

## Similar Questions

- [二维区域和检索 - 矩阵可修改](https://leetcode.cn/problems/range-sum-query-2d-mutable/) (Medium)
- [计算街道上满足所需亮度的位置数量](https://leetcode.cn/problems/count-positions-on-street-with-required-brightness/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def rangeAddQueries(self, n: int, queries: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> rangeAddQueries(int n, vector<vector<int>>& queries) {
        
    }
};
```

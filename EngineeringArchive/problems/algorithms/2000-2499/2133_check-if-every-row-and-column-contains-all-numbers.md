---
id: "2133"
slug: "check-if-every-row-and-column-contains-all-numbers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","matrix"]
ac_rate: 58.09157256454014
likes: 33
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-every-row-and-column-contains-all-numbers/"
leetcode_com_url: "https://leetcode.com/problems/check-if-every-row-and-column-contains-all-numbers/"
---

# 2133. 检查是否每一行每一列都包含全部整数 / Check if Every Row and Column Contains All Numbers

## 中文题目

对一个大小为 `n x n` 的矩阵而言，如果其每一行和每一列都包含从 `1` 到 `n` 的 **全部** 整数（含 `1` 和 `n`），则认为该矩阵是一个 **有效** 矩阵。

给你一个大小为 `n x n` 的整数矩阵 `matrix` ，请你判断矩阵是否为一个有效矩阵：如果是，返回 `true` ；否则，返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/21/example1drawio.png)

```
输入：matrix = [[1,2,3],[3,1,2],[2,3,1]]
输出：true
解释：在此例中，n = 3 ，每一行和每一列都包含数字 1、2、3 。
因此，返回 true 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/21/example2drawio.png)

```
输入：matrix = [[1,1,1],[1,2,3],[1,2,3]]
输出：false
解释：在此例中，n = 3 ，但第一行和第一列不包含数字 2 和 3 。
因此，返回 false 。
```

**提示：**

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 100`
- `1 <= matrix[i][j] <= n`

## English Statement

An `n x n` matrix is **valid** if every row and every column contains **all** the integers from `1` to `n` (**inclusive**).

Given an `n x n` integer matrix `matrix`, return `true` *if the matrix is **valid**.* Otherwise, return `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/21/example1drawio.png)

```
Input: matrix = [[1,2,3],[3,1,2],[2,3,1]]
Output: true
Explanation: In this case, n = 3, and every row and column contains the numbers 1, 2, and 3.
Hence, we return true.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/21/example2drawio.png)

```
Input: matrix = [[1,1,1],[1,2,3],[1,2,3]]
Output: false
Explanation: In this case, n = 3, but the first row and the first column do not contain the numbers 2 or 3.
Hence, we return false.
```

**Constraints:**

- `n == matrix.length == matrix[i].length`
- `1 <= n <= 100`
- `1 <= matrix[i][j] <= n`

## Hints

- Use for loops to check each row for every number from 1 to n. Similarly, do the same for each column.
- For each check, you can keep a set of the unique elements in the checked row/col. By the end of the check, the size of the set should be n.

## Similar Questions

- [有效的数独](https://leetcode.cn/problems/valid-sudoku/) (Medium)
- [矩阵对角线元素的和](https://leetcode.cn/problems/matrix-diagonal-sum/) (Easy)
- [找出叠涂元素](https://leetcode.cn/problems/first-completely-painted-row-or-column/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkValid(vector<vector<int>>& matrix) {
        
    }
};
```

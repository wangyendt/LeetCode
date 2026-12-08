---
id: "221"
slug: "maximal-square"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 52.24947442186405
likes: 1956
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximal-square/"
leetcode_com_url: "https://leetcode.com/problems/maximal-square/"
---

# 221. 最大正方形 / Maximal Square

## 中文题目

在一个由 `'0'` 和 `'1'` 组成的二维矩阵内，找到只包含 `'1'` 的最大正方形，并返回其面积。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/11/26/max1grid.jpg)

```
输入：matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
输出：4
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2020/11/26/max2grid.jpg)

```
输入：matrix = [["0","1"],["1","0"]]
输出：1
```

**示例 3：**

```
输入：matrix = [["0"]]
输出：0
```

**提示：**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 300`
- `matrix[i][j]` 为 `'0'` 或 `'1'`

## English Statement

Given an `m x n` binary `matrix` filled with `0`'s and `1`'s, *find the largest square containing only* `1`'s *and return its area*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/11/26/max1grid.jpg)

```
Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
Output: 4
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/11/26/max2grid.jpg)

```
Input: matrix = [["0","1"],["1","0"]]
Output: 1
```

**Example 3:**

```
Input: matrix = [["0"]]
Output: 0
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 300`
- `matrix[i][j]` is `'0'` or `'1'`.

## Hints

_No hints available._

## Similar Questions

- [最大矩形](https://leetcode.cn/problems/maximal-rectangle/) (Hard)
- [最大加号标志](https://leetcode.cn/problems/largest-plus-sign/) (Medium)
- [统计可以提取的工件](https://leetcode.cn/problems/count-artifacts-that-can-be-extracted/) (Medium)
- [用邮票贴满网格图](https://leetcode.cn/problems/stamping-the-grid/) (Hard)
- [最大化网格图中正方形空洞的面积](https://leetcode.cn/problems/maximize-area-of-square-hole-in-grid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximalSquare(vector<vector<char>>& matrix) {
        
    }
};
```

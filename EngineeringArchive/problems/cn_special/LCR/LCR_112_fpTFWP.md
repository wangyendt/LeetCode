---
id: "LCR 112"
slug: "fpTFWP"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","graph","topological-sort","memoization","array","dynamic-programming","matrix"]
ac_rate: 57.84826144366197
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/fpTFWP/"
leetcode_com_url: "https://leetcode.com/problems/fpTFWP/"
---

# LCR 112. 矩阵中的最长递增路径

## 中文题目

给定一个 `m x n` 整数矩阵 `matrix` ，找出其中 **最长递增路径** 的长度。

对于每个单元格，你可以往上，下，左，右四个方向移动。 **不能** 在 **对角线** 方向上移动或移动到 **边界外**（即不允许环绕）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/01/05/grid1.jpg)

```
输入：matrix = [[9,9,4],[6,6,8],[2,1,1]]
输出：4 
解释：最长递增路径为 [1, 2, 6, 9]。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/01/27/tmp-grid.jpg)

```
输入：matrix = [[3,4,5],[3,2,6],[2,2,1]]
输出：4 
解释：最长递增路径是 [3, 4, 5, 6]。注意不允许在对角线方向上移动。
```

**示例 3：**

```
输入：matrix = [[1]]
输出：1
```

**提示：**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 200`
- `0 <= matrix[i][j] <= 231 - 1`

注意：本题与主站 329 题相同： [https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestIncreasingPath(vector<vector<int>>& matrix) {

    }
};
```

---
id: "85"
slug: "maximal-rectangle"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","dynamic-programming","matrix","monotonic-stack"]
ac_rate: 57.07469743878413
likes: 1863
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximal-rectangle/"
leetcode_com_url: "https://leetcode.com/problems/maximal-rectangle/"
---

# 85. 最大矩形 / Maximal Rectangle

## 中文题目

给定一个仅包含 `0` 和 `1` 、大小为 `rows x cols` 的二维二进制矩阵，找出只包含 `1` 的最大矩形，并返回其面积。

**示例 1：**

![](https://pic.leetcode.cn/1722912576-boIxpm-image.png)

```
输入：matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
输出：6
解释：最大矩形如上图所示。
```

**示例 2：**

```
输入：matrix = [["0"]]
输出：0
```

**示例 3：**

```
输入：matrix = [["1"]]
输出：1
```

**提示：**

- `rows == matrix.length`
- `cols == matrix[0].length`
- `1 <= rows, cols <= 200`
- `matrix[i][j]` 为 `'0'` 或 `'1'`

## English Statement

Given a `rows x cols` binary `matrix` filled with `0`'s and `1`'s, find the largest rectangle containing only `1`'s and return *its area*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/09/14/maximal.jpg)

```
Input: matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
Output: 6
Explanation: The maximal rectangle is shown in the above picture.
```

**Example 2:**

```
Input: matrix = [["0"]]
Output: 0
```

**Example 3:**

```
Input: matrix = [["1"]]
Output: 1
```

**Constraints:**

- `rows == matrix.length`
- `cols == matrix[i].length`
- `1 <= rows, cols <= 200`
- `matrix[i][j]` is `'0'` or `'1'`.

## Hints

_No hints available._

## Similar Questions

- [柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram/) (Hard)
- [最大正方形](https://leetcode.cn/problems/maximal-square/) (Medium)
- [查找最大元素不超过 K 的有序子矩阵](https://leetcode.cn/problems/find-sorted-submatrices-with-maximum-element-at-most-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximalRectangle(vector<vector<char>>& matrix) {
        
    }
};
```

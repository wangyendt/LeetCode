---
id: "LCR 107"
slug: "2bCMpM"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","dynamic-programming","matrix"]
ac_rate: 50.06370651729692
likes: 70
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/2bCMpM/"
leetcode_com_url: "https://leetcode.com/problems/2bCMpM/"
---

# LCR 107. 01 矩阵

## 中文题目

给定一个由 `0` 和 `1` 组成的矩阵 `mat` ，请输出一个大小相同的矩阵，其中每一个格子是 `mat` 中对应位置元素到最近的 `0` 的距离。

两个相邻元素间的距离为 `1`。

**示例 1：**

![](https://pic.leetcode.cn/1626667201-NCWmuP-image.png)

```
输入：mat = [[0,0,0],[0,1,0],[0,0,0]]
输出：[[0,0,0],[0,1,0],[0,0,0]]
```

**示例 2：**

![](https://pic.leetcode.cn/1626667205-xFxIeK-image.png)

```
输入：mat = [[0,0,0],[0,1,0],[1,1,1]]
输出：[[0,0,0],[0,1,0],[1,2,1]]
```

**提示：**

- `m == mat.length`
- `n == mat[i].length`
- `1 <= m, n <= 104`
- `1 <= m * n <= 104`
- `mat[i][j] is either 0 or 1.`
- `mat` 中至少有一个 `0 `

注意：本题与主站 542 题相同：[https://leetcode.cn/problems/01-matrix/](https://leetcode.cn/problems/01-matrix/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> updateMatrix(vector<vector<int>>& mat) {

    }
};
```

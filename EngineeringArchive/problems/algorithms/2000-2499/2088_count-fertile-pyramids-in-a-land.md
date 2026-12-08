---
id: "2088"
slug: "count-fertile-pyramids-in-a-land"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 66.56656656656656
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-fertile-pyramids-in-a-land/"
leetcode_com_url: "https://leetcode.com/problems/count-fertile-pyramids-in-a-land/"
---

# 2088. 统计农场中肥沃金字塔的数目 / Count Fertile Pyramids in a Land

## 中文题目

有一个 **矩形网格** 状的农场，划分为 `m` 行 `n` 列的单元格。每个格子要么是 **肥沃的** （用 `1` 表示），要么是 **贫瘠** 的（用 `0` 表示）。网格图以外的所有与格子都视为贫瘠的。

农场中的 **金字塔** 区域定义如下：

1. 区域内格子数目 **大于** `1` 且所有格子都是 **肥沃的** 。
2. 金字塔 **顶端** 是这个金字塔 **最上方** 的格子。金字塔的高度是它所覆盖的行数。令 `(r, c)` 为金字塔的顶端且高度为 `h` ，那么金字塔区域内包含的任一格子 `(i, j)` 需满足 `r <= i <= r + h - 1` **且** `c - (i - r) <= j <= c + (i - r)` 。

一个 **倒金字塔** 类似定义如下：

1. 区域内格子数目 **大于** `1` 且所有格子都是 **肥沃的** 。
2. 倒金字塔的 **顶端** 是这个倒金字塔 **最下方** 的格子。倒金字塔的高度是它所覆盖的行数。令 `(r, c)` 为金字塔的顶端且高度为 `h` ，那么金字塔区域内包含的任一格子 `(i, j)` 需满足 `r - h + 1 <= i <= r` **且** `c - (r - i) <= j <= c + (r - i)` 。

下图展示了部分符合定义和不符合定义的金字塔区域。黑色区域表示肥沃的格子。

![](https://assets.leetcode.com/uploads/2021/11/08/image.png)

给你一个下标从 **0** 开始且大小为 `m x n` 的二进制矩阵 `grid` ，它表示农场，请你返回 `grid` 中金字塔和倒金字塔的 **总数目** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/10/23/eg11.png) ![](https://assets.leetcode.com/uploads/2021/10/23/exa12.png) ![](https://assets.leetcode.com/uploads/2021/10/23/exa13.png)

```
输入：grid = [[0,1,1,0],[1,1,1,1]]
输出：2
解释：
2 个可能的金字塔区域分别如上图蓝色和红色区域所示。
这个网格图中没有倒金字塔区域。
所以金字塔区域总数为 2 + 0 = 2 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/10/23/eg21.png) ![](https://assets.leetcode.com/uploads/2021/10/23/exa22.png) ![](https://assets.leetcode.com/uploads/2021/10/23/exa23.png)

```
输入：grid = [[1,1,1],[1,1,1]]
输出：2
解释：
金字塔区域如上图蓝色区域所示，倒金字塔如上图红色区域所示。
所以金字塔区域总数目为 1 + 1 = 2 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/10/23/eg3.png)

```
输入：grid = [[1,0,1],[0,0,0],[1,0,1]]
输出：0
解释：
网格图中没有任何金字塔或倒金字塔区域。
```

**示例 4：**

![](https://assets.leetcode.com/uploads/2021/10/23/eg41.png) ![](https://assets.leetcode.com/uploads/2021/10/23/eg42.png) ![](https://assets.leetcode.com/uploads/2021/10/23/eg43.png) ![](https://assets.leetcode.com/uploads/2021/10/23/eg44.png)

```
输入：grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
输出：13
解释：
有 7 个金字塔区域。上图第二和第三张图中展示了它们中的 3 个。
有 6 个倒金字塔区域。上图中最后一张图展示了它们中的 2 个。
所以金字塔区域总数目为 7 + 6 = 13.
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `grid[i][j]` 要么是 `0` ，要么是 `1` 。

## English Statement

A farmer has a **rectangular grid** of land with `m` rows and `n` columns that can be divided into unit cells. Each cell is either **fertile** (represented by a `1`) or **barren** (represented by a `0`). All cells outside the grid are considered barren.

A **pyramidal plot** of land can be defined as a set of cells with the following criteria:

1. The number of cells in the set has to be **greater than** `1` and all cells must be **fertile**.
2. The **apex** of a pyramid is the **topmost** cell of the pyramid. The **height** of a pyramid is the number of rows it covers. Let `(r, c)` be the apex of the pyramid, and its height be `h`. Then, the plot comprises of cells `(i, j)` where `r <= i <= r + h - 1` **and** `c - (i - r) <= j <= c + (i - r)`.

An **inverse pyramidal plot** of land can be defined as a set of cells with similar criteria:

1. The number of cells in the set has to be **greater than** `1` and all cells must be **fertile**.
2. The **apex** of an inverse pyramid is the **bottommost** cell of the inverse pyramid. The **height** of an inverse pyramid is the number of rows it covers. Let `(r, c)` be the apex of the pyramid, and its height be `h`. Then, the plot comprises of cells `(i, j)` where `r - h + 1 <= i <= r` **and** `c - (r - i) <= j <= c + (r - i)`.

Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.

![](https://assets.leetcode.com/uploads/2021/11/08/image.png)

Given a **0-indexed** `m x n` binary matrix `grid` representing the farmland, return *the **total number** of pyramidal and inverse pyramidal plots that can be found in* `grid`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/22/1.JPG)

```
Input: grid = [[0,1,1,0],[1,1,1,1]]
Output: 2
Explanation: The 2 possible pyramidal plots are shown in blue and red respectively.
There are no inverse pyramidal plots in this grid. 
Hence total number of pyramidal and inverse pyramidal plots is 2 + 0 = 2.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/22/2.JPG)

```
Input: grid = [[1,1,1],[1,1,1]]
Output: 2
Explanation: The pyramidal plot is shown in blue, and the inverse pyramidal plot is shown in red. 
Hence the total number of plots is 1 + 1 = 2.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/12/22/3.JPG)

```
Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
Output: 13
Explanation: There are 7 pyramidal plots, 3 of which are shown in the 2nd and 3rd figures.
There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
The total number of plots is 7 + 6 = 13.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `grid[i][j]` is either `0` or `1`.

## Hints

- Think about how dynamic programming can help solve the problem.
- For any fixed cell (r, c), can you calculate the maximum height of the pyramid for which it is the apex? Let us denote this value as dp\[r\]\[c\].
- How will the values at dp\[r+1\]\[c-1\] and dp\[r+1\]\[c+1\] help in determining the value at dp\[r\]\[c\]?
- For the cell (r, c), is there a relation between the number of pyramids for which it serves as the apex and dp\[r\]\[c\]? How does it help in calculating the answer?

## Similar Questions

- [统计全为 1 的正方形子矩阵](https://leetcode.cn/problems/count-square-submatrices-with-all-ones/) (Medium)
- [矩阵中最大的三个菱形和](https://leetcode.cn/problems/get-biggest-three-rhombus-sums-in-a-grid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPyramids(vector<vector<int>>& grid) {
        
    }
};
```

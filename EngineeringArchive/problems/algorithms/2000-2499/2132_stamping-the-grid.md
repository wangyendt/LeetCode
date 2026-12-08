---
id: "2132"
slug: "stamping-the-grid"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","matrix","prefix-sum"]
ac_rate: 52.08683641604612
likes: 178
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/stamping-the-grid/"
leetcode_com_url: "https://leetcode.com/problems/stamping-the-grid/"
---

# 2132. 用邮票贴满网格图 / Stamping the Grid

## 中文题目

给你一个 `m x n` 的二进制矩阵 `grid` ，每个格子要么为 `0` （空）要么为 `1` （被占据）。

给你邮票的尺寸为 `stampHeight x stampWidth` 。我们想将邮票贴进二进制矩阵中，且满足以下 **限制** 和 **要求** ：

1. 覆盖所有 **空** 格子。
2. 不覆盖任何 **被占据** 的格子。
3. 我们可以放入任意数目的邮票。
4. 邮票可以相互有 **重叠** 部分。
5. 邮票不允许 **旋转** 。
6. 邮票必须完全在矩阵 **内** 。

如果在满足上述要求的前提下，可以放入邮票，请返回 `true` ，否则返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/11/03/ex1.png)

```
输入：grid = [[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]], stampHeight = 4, stampWidth = 3
输出：true
解释：我们放入两个有重叠部分的邮票（图中标号为 1 和 2），它们能覆盖所有与空格子。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/11/03/ex2.png)

```
输入：grid = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], stampHeight = 2, stampWidth = 2 
输出：false 
解释：没办法放入邮票覆盖所有的空格子，且邮票不超出网格图以外。
```

**提示：**

- `m == grid.length`
- `n == grid[r].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 2 * 105`
- `grid[r][c]` 要么是 `0` ，要么是 `1` 。
- `1 <= stampHeight, stampWidth <= 105`

## English Statement

You are given an `m x n` binary matrix `grid` where each cell is either `0` (empty) or `1` (occupied).

You are then given stamps of size `stampHeight x stampWidth`. We want to fit the stamps such that they follow the given **restrictions** and **requirements**:

1. Cover all the **empty** cells.
2. Do not cover any of the **occupied** cells.
3. We can put as **many** stamps as we want.
4. Stamps can **overlap** with each other.
5. Stamps are not allowed to be **rotated**.
6. Stamps must stay completely **inside** the grid.

Return `true` *if it is possible to fit the stamps while following the given restrictions and requirements. Otherwise, return* `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/11/03/ex1.png)

```
Input: grid = [[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]], stampHeight = 4, stampWidth = 3
Output: true
Explanation: We have two overlapping stamps (labeled 1 and 2 in the image) that are able to cover all the empty cells.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/11/03/ex2.png)

```
Input: grid = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], stampHeight = 2, stampWidth = 2 
Output: false 
Explanation: There is no way to fit the stamps onto all the empty cells without the stamps going outside the grid.
```

**Constraints:**

- `m == grid.length`
- `n == grid[r].length`
- `1 <= m, n <= 105`
- `1 <= m * n <= 2 * 105`
- `grid[r][c]` is either `0` or `1`.
- `1 <= stampHeight, stampWidth <= 105`

## Hints

- Can we use prefix sums here?

## Similar Questions

- [最大正方形](https://leetcode.cn/problems/maximal-square/) (Medium)
- [轰炸敌人](https://leetcode.cn/problems/bomb-enemy/) (Medium)
- [矩阵区域和](https://leetcode.cn/problems/matrix-block-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def possibleToStamp(self, grid: List[List[int]], stampHeight: int, stampWidth: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool possibleToStamp(vector<vector<int>>& grid, int stampHeight, int stampWidth) {
        
    }
};
```

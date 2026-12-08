---
id: "1591"
slug: "strange-printer-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","topological-sort","array","directed-acyclic-graph","matrix"]
ac_rate: 66.50681852240372
likes: 70
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/strange-printer-ii/"
leetcode_com_url: "https://leetcode.com/problems/strange-printer-ii/"
---

# 1591. 奇怪的打印机 II / Strange Printer II

## 中文题目

给你一个奇怪的打印机，它有如下两个特殊的打印规则：

- 每一次操作时，打印机会用同一种颜色打印一个矩形的形状，每次打印会覆盖矩形对应格子里原本的颜色。
- 一旦矩形根据上面的规则使用了一种颜色，那么 **相同的颜色不能再被使用** 。

给你一个初始没有颜色的 `m x n` 的矩形 `targetGrid` ，其中 `targetGrid[row][col]` 是位置 `(row, col)` 的颜色。

如果你能按照上述规则打印出矩形 `targetGrid` ，请你返回 `true` ，否则返回 `false` 。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/19/sample_1_1929.png)

```
输入：targetGrid = [[1,1,1,1],[1,2,2,1],[1,2,2,1],[1,1,1,1]]
输出：true
```

**示例 2：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/09/19/sample_2_1929.png)

```
输入：targetGrid = [[1,1,1,1],[1,1,3,3],[1,1,3,4],[5,5,1,4]]
输出：true
```

**示例 3：**

```
输入：targetGrid = [[1,2,1],[2,1,2],[1,2,1]]
输出：false
解释：没有办法得到 targetGrid ，因为每一轮操作使用的颜色互不相同。
```

**示例 4：**

```
输入：targetGrid = [[1,1,1],[3,1,3]]
输出：false
```

**提示：**

- `m == targetGrid.length`
- `n == targetGrid[i].length`
- `1 <= m, n <= 60`
- `1 <= targetGrid[row][col] <= 60`

## English Statement

There is a strange printer with the following two special requirements:

- On each turn, the printer will print a solid rectangular pattern of a single color on the grid. This will cover up the existing colors in the rectangle.
- Once the printer has used a color for the above operation, **the same color cannot be used again**.

You are given a `m x n` matrix `targetGrid`, where `targetGrid[row][col]` is the color in the position `(row, col)` of the grid.

Return `true` *if it is possible to print the matrix* `targetGrid`*,* *otherwise, return* `false`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/23/print1.jpg)

```
Input: targetGrid = [[1,1,1,1],[1,2,2,1],[1,2,2,1],[1,1,1,1]]
Output: true
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/23/print2.jpg)

```
Input: targetGrid = [[1,1,1,1],[1,1,3,3],[1,1,3,4],[5,5,1,4]]
Output: true
```

**Example 3:**

```
Input: targetGrid = [[1,2,1],[2,1,2],[1,2,1]]
Output: false
Explanation: It is impossible to form targetGrid because it is not allowed to print the same color in different turns.
```

**Constraints:**

- `m == targetGrid.length`
- `n == targetGrid[i].length`
- `1 <= m, n <= 60`
- `1 <= targetGrid[row][col] <= 60`

## Hints

- Try thinking in reverse. Given the grid, how can you tell if a colour was painted last?

## Similar Questions

- [奇怪的打印机](https://leetcode.cn/problems/strange-printer/) (Hard)
- [图中的最长环](https://leetcode.cn/problems/longest-cycle-in-a-graph/) (Hard)
- [通过移动项目到空白区域来排序数组](https://leetcode.cn/problems/sort-array-by-moving-items-to-empty-space/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isPrintable(self, targetGrid: list[list[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPrintable(vector<vector<int>>& targetGrid) {
        
    }
};
```

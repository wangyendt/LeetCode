---
id: "3529"
slug: "count-cells-in-overlapping-horizontal-and-vertical-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","matrix","string-matching","hash-function","rolling-hash"]
ac_rate: 42.97157622739018
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/"
leetcode_com_url: "https://leetcode.com/problems/count-cells-in-overlapping-horizontal-and-vertical-substrings/"
---

# 3529. 统计水平子串和垂直子串重叠格子的数目 / Count Cells in Overlapping Horizontal and Vertical Substrings

## 中文题目

给你一个由字符组成的 `m x n` 矩阵 `grid` 和一个字符串 `pattern`。

**水平子串** 是从左到右的一段连续字符序列。如果子串到达了某行的末尾，它将换行并从下一行的第一个字符继续。**不会** 从最后一行回到第一行。

**垂直子串** 是从上到下的一段连续字符序列。如果子串到达了某列的底部，它将换列并从下一列的第一个字符继续。**不会** 从最后一列回到第一列。

请统计矩阵中满足以下条件的单元格数量：

- 该单元格必须属于 **至少** 一个等于 `pattern` 的水平子串，且属于 **至少** 一个等于 `pattern` 的垂直子串。

返回满足条件的单元格数量。

**示例 1：**

![](https://pic.leetcode.cn/1745660164-PjoTAy-gridtwosubstringsdrawio.png)

**输入：** grid = \[\["a","a","c","c"\],\["b","b","b","c"\],\["a","a","b","a"\],\["c","a","a","c"\],\["a","a","b","a"\]\], pattern = "abaca"

**输出：** 1

**解释：**

`"abaca"` 作为一个水平子串（蓝色）和一个垂直子串（红色）各出现一次，并在一个单元格（紫色）处相交。

**示例 2：**

![](https://pic.leetcode.cn/1745660201-bMoajW-gridexample2fixeddrawio.png)

**输入：** grid = \[\["c","a","a","a"\],\["a","a","b","a"\],\["b","b","a","a"\],\["a","a","b","a"\]\], pattern = "aba"

**输出：** 4

**解释：**

上述被标记的单元格都同时属于至少一个 `"aba"` 的水平和垂直子串。

**示例 3：**

**输入：** grid = \[\["a"\]\], pattern = "a"

**输出：** 1

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `1 <= pattern.length <= m * n`
- `grid` 和 `pattern` 仅由小写英文字母组成。

## English Statement

You are given an `m x n` matrix `grid` consisting of characters and a string `pattern`.

A **horizontal substring** is a contiguous sequence of characters read from left to right. If the end of a row is reached before the substring is complete, it wraps to the first column of the next row and continues as needed. You do **not** wrap from the bottom row back to the top.

A **vertical substring** is a contiguous sequence of characters read from top to bottom. If the bottom of a column is reached before the substring is complete, it wraps to the first row of the next column and continues as needed. You do **not** wrap from the last column back to the first.

Count the number of cells in the matrix that satisfy the following condition:

- The cell must be part of **at least** one horizontal substring and **at least** one vertical substring, where **both** substrings are equal to the given `pattern`.

Return the count of these cells.

**Example 1:**

![](https://assets.leetcode.com/uploads/2025/03/03/gridtwosubstringsdrawio.png)

**Input:** grid = \[\["a","a","c","c"\],\["b","b","b","c"\],\["a","a","b","a"\],\["c","a","a","c"\],\["a","a","b","a"\]\], pattern = "abaca"

**Output:** 1

**Explanation:**

The pattern `"abaca"` appears once as a horizontal substring (colored blue) and once as a vertical substring (colored red), intersecting at one cell (colored purple).

**Example 2:**

![](https://assets.leetcode.com/uploads/2025/03/03/gridexample2fixeddrawio.png)

**Input:** grid = \[\["c","a","a","a"\],\["a","a","b","a"\],\["b","b","a","a"\],\["a","a","b","a"\]\], pattern = "aba"

**Output:** 4

**Explanation:**

The cells colored above are all part of at least one horizontal and one vertical substring matching the pattern `"aba"`.

**Example 3:**

**Input:** grid = \[\["a"\]\], pattern = "a"

**Output:** 1

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 105`
- `1 <= pattern.length <= m * n`
- `grid` and `pattern` consist of only lowercase English letters.

## Hints

- Use a string hashing or pattern matching algorithm to efficiently find all horizontal and vertical occurrences of the pattern in the grid.
- Track the positions of each match and count only the cells that appear in both horizontal and vertical matches.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCells(vector<vector<char>>& grid, string pattern) {
        
    }
};
```

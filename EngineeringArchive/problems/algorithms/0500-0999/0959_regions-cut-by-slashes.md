---
id: "959"
slug: "regions-cut-by-slashes"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","array","hash-table","matrix","planar-graph"]
ac_rate: 74.27809610256992
likes: 401
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/regions-cut-by-slashes/"
leetcode_com_url: "https://leetcode.com/problems/regions-cut-by-slashes/"
---

# 959. 由斜杠划分区域 / Regions Cut By Slashes

## 中文题目

在由 `1 x 1` 方格组成的 `n x n` 网格 `grid` 中，每个 `1 x 1` 方块由 `'/'`、`'\'` 或空格构成。这些字符会将方块划分为一些共边的区域。

给定网格 `grid` 表示为一个字符串数组，返回 *区域的数量* 。

请注意，反斜杠字符是转义的，因此 `'\'` 用 `'\\'` 表示。

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/12/15/1.png)

```
输入：grid = [" /","/ "]
输出：2
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2018/12/15/2.png)

```
输入：grid = [" /","  "]
输出：1
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2018/12/15/4.png)

```
输入：grid = ["/\\","\\/"]
输出：5
解释：回想一下，因为 \ 字符是转义的，所以 "/\\" 表示 /\，而 "\\/" 表示 \/。
```

**提示：**

- `n == grid.length == grid[i].length`
- `1 <= n <= 30`
- `grid[i][j]` 是 `'/'`、`'\'`、或 `' '`

## English Statement

An `n x n` grid is composed of `1 x 1` squares where each `1 x 1` square consists of a `'/'`, `'\'`, or blank space `' '`. These characters divide the square into contiguous regions.

Given the grid `grid` represented as a string array, return *the number of regions*.

Note that backslash characters are escaped, so a `'\'` is represented as `'\\'`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/12/15/1.png)

```
Input: grid = [" /","/ "]
Output: 2
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2018/12/15/2.png)

```
Input: grid = [" /","  "]
Output: 1
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2018/12/15/4.png)

```
Input: grid = ["/\\","\\/"]
Output: 5
Explanation: Recall that because \ characters are escaped, "\\/" refers to \/, and "/\\" refers to /\.
```

**Constraints:**

- `n == grid.length == grid[i].length`
- `1 <= n <= 30`
- `grid[i][j]` is either `'/'`, `'\'`, or `' '`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def regionsBySlashes(self, grid: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int regionsBySlashes(vector<string>& grid) {
        
    }
};
```

---
id: "LCR 129"
slug: "ju-zhen-zhong-de-lu-jing-lcof"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","backtracking","matrix"]
ac_rate: 45.77934396160756
likes: 848
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/ju-zhen-zhong-de-lu-jing-lcof/"
leetcode_com_url: "https://leetcode.com/problems/ju-zhen-zhong-de-lu-jing-lcof/"
---

# LCR 129. 字母迷宫

## 中文题目

字母迷宫游戏初始界面记作 `m x n` 二维字符串数组 `grid`，请判断玩家是否能在 `grid` 中找到目标单词 `target`。  
 注意：寻找单词时 **必须** 按照字母顺序，通过水平或垂直方向相邻的单元格内的字母构成，同时，同一个单元格内的字母 **不允许被重复使用** 。

![](https://assets.leetcode.com/uploads/2020/11/04/word2.jpg)

**示例 1：**

```
输入：grid = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], target = "ABCCED"
输出：true
```

**示例 2：**

```
输入：grid = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], target = "SEE"
输出：true
```

**示例 3：**

```
输入：grid = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], target = "ABCB"
输出：false
```

**提示：**

- `m == grid.length`
- `n = grid[i].length`
- `1 <= m, n <= 6`
- `1 <= target.length <= 15`
- `grid` 和 `target` 仅由大小写英文字母组成

**注意：**本题与主站 79 题相同：[https://leetcode.cn/problems/word-search/](https://leetcode.cn/problems/word-search/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def wordPuzzle(self, grid: List[List[str]], target: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool wordPuzzle(vector<vector<char>>& grid, string target) {
        
    }
};
```

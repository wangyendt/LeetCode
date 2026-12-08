---
id: "2018"
slug: "check-if-word-can-be-placed-in-crossword"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration","matrix"]
ac_rate: 45.012141816415735
likes: 20
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-word-can-be-placed-in-crossword/"
leetcode_com_url: "https://leetcode.com/problems/check-if-word-can-be-placed-in-crossword/"
---

# 2018. 判断单词是否能放入填字游戏内 / Check if Word Can Be Placed In Crossword

## 中文题目

给你一个 `m x n` 的矩阵 `board` ，它代表一个填字游戏 **当前** 的状态。填字游戏格子中包含小写英文字母（已填入的单词），表示 **空** 格的 `' '` 和表示 **障碍** 格子的 `'#'` 。

如果满足以下条件，那么我们可以 **水平** （从左到右 **或者** 从右到左）或 **竖直** （从上到下 **或者** 从下到上）填入一个单词：

- 该单词不占据任何 `'#'` 对应的格子。
- 每个字母对应的格子要么是 `' '` （空格）要么与 `board` 中已有字母 **匹配** 。
- 如果单词是 **水平** 放置的，那么该单词左边和右边 **相邻** 格子不能为 `' '` 或小写英文字母。
- 如果单词是 **竖直** 放置的，那么该单词上边和下边 **相邻** 格子不能为 `' '` 或小写英文字母。

给你一个字符串 `word` ，如果 `word` 可以被放入 `board` 中，请你返回 `true` ，否则请返回 `false` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/09/18/crossword-1.png)

```
输入：board = [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], word = "abc"
输出：true
解释：单词 "abc" 可以如上图放置（从上往下）。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/09/18/c2.png)

```
输入：board = [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], word = "ac"
输出：false
解释：无法放置单词，因为放置该单词后上方或者下方相邻格会有空格。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/09/18/crossword-2.png)

```
输入：board = [["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], word = "ca"
输出：true
解释：单词 "ca" 可以如上图放置（从右到左）。
```

**提示：**

- `m == board.length`
- `n == board[i].length`
- `1 <= m * n <= 2 * 105`
- `board[i][j]` 可能为 `' '` ，`'#'` 或者一个小写英文字母。
- `1 <= word.length <= max(m, n)`
- `word` 只包含小写英文字母。

## English Statement

You are given an `m x n` matrix `board`, representing the **current** state of a crossword puzzle. The crossword contains lowercase English letters (from solved words), `' '` to represent any **empty** cells, and `'#'` to represent any **blocked** cells.

A word can be placed **horizontally** (left to right **or** right to left) or **vertically** (top to bottom **or** bottom to top) in the board if:

- It does not occupy a cell containing the character `'#'`.
- The cell each letter is placed in must either be `' '` (empty) or **match** the letter already on the `board`.
- There must not be any empty cells `' '` or other lowercase letters **directly left or right** of the word if the word was placed **horizontally**.
- There must not be any empty cells `' '` or other lowercase letters **directly above or below** the word if the word was placed **vertically**.

Given a string `word`, return `true` *if* `word` *can be placed in* `board`*, or* `false` ***otherwise***.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/10/04/crossword-ex1-1.png)

```
Input: board = [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], word = "abc"
Output: true
Explanation: The word "abc" can be placed as shown above (top to bottom).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/10/04/crossword-ex2-1.png)

```
Input: board = [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], word = "ac"
Output: false
Explanation: It is impossible to place the word because there will always be a space/letter above or below it.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/10/04/crossword-ex3-1.png)

```
Input: board = [["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], word = "ca"
Output: true
Explanation: The word "ca" can be placed as shown above (right to left). 
```

**Constraints:**

- `m == board.length`
- `n == board[i].length`
- `1 <= m * n <= 2 * 105`
- `board[i][j]` will be `' '`, `'#'`, or a lowercase English letter.
- `1 <= word.length <= max(m, n)`
- `word` will contain only lowercase English letters.

## Hints

- Check all possible placements for the word.
- There is a limited number of places where a word can start.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def placeWordInCrossword(self, board: list[list[str]], word: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool placeWordInCrossword(vector<vector<char>>& board, string word) {
        
    }
};
```

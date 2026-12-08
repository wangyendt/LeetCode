---
id: "3274"
slug: "check-if-two-chessboard-squares-have-the-same-color"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 79.2907192907193
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-two-chessboard-squares-have-the-same-color/"
leetcode_com_url: "https://leetcode.com/problems/check-if-two-chessboard-squares-have-the-same-color/"
---

# 3274. 检查棋盘方格颜色是否相同 / Check if Two Chessboard Squares Have the Same Color

## 中文题目

给你两个字符串 `coordinate1` 和 `coordinate2`，代表 `8 x 8` 国际象棋棋盘上的两个方格的坐标。

以下是棋盘的参考图。

![](https://assets.leetcode.com/uploads/2024/07/17/screenshot-2021-02-20-at-22159-pm.png)

如果这两个方格颜色相同，返回 `true`，否则返回 `false`。

坐标总是表示有效的棋盘方格。坐标的格式总是先字母（表示列），再数字（表示行）。

**示例 1：**

**输入：** coordinate1 = "a1", coordinate2 = "c3"

**输出：** true

**解释：**

两个方格均为黑色。

**示例 2：**

**输入：** coordinate1 = "a1", coordinate2 = "h3"

**输出：** false

**解释：**

方格 `"a1"` 是黑色，而 `"h3"` 是白色。

**提示：**

- `coordinate1.length == coordinate2.length == 2`
- `'a' <= coordinate1[0], coordinate2[0] <= 'h'`
- `'1' <= coordinate1[1], coordinate2[1] <= '8'`

## English Statement

You are given two strings, `coordinate1` and `coordinate2`, representing the coordinates of a square on an `8 x 8` chessboard.

Below is the chessboard for reference.

![](https://assets.leetcode.com/uploads/2024/07/17/screenshot-2021-02-20-at-22159-pm.png)

Return `true` if these two squares have the same color and `false` otherwise.

The coordinate will always represent a valid chessboard square. The coordinate will always have the letter first (indicating its column), and the number second (indicating its row).

**Example 1:**

**Input:** coordinate1 = "a1", coordinate2 = "c3"

**Output:** true

**Explanation:**

Both squares are black.

**Example 2:**

**Input:** coordinate1 = "a1", coordinate2 = "h3"

**Output:** false

**Explanation:**

Square `"a1"` is black and `"h3"` is white.

**Constraints:**

- `coordinate1.length == coordinate2.length == 2`
- `'a' <= coordinate1[0], coordinate2[0] <= 'h'`
- `'1' <= coordinate1[1], coordinate2[1] <= '8'`

## Hints

- The color of the chessboard is black the sum of row coordinates and column coordinates is even. Otherwise, it's white.

## Similar Questions

- [判断国际象棋棋盘中一个格子的颜色](https://leetcode.cn/problems/determine-color-of-a-chessboard-square/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkTwoChessboards(string coordinate1, string coordinate2) {
        
    }
};
```

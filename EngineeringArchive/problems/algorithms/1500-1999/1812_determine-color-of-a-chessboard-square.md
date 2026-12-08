---
id: "1812"
slug: "determine-color-of-a-chessboard-square"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 82.7056789336211
likes: 73
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/determine-color-of-a-chessboard-square/"
leetcode_com_url: "https://leetcode.com/problems/determine-color-of-a-chessboard-square/"
---

# 1812. 判断国际象棋棋盘中一个格子的颜色 / Determine Color of a Chessboard Square

## 中文题目

给你一个坐标 `coordinates` ，它是一个字符串，表示国际象棋棋盘中一个格子的坐标。下图是国际象棋棋盘示意图。

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/04/03/chessboard.png)

如果所给格子的颜色是白色，请你返回 `true`，如果是黑色，请返回 `false` 。

给定坐标一定代表国际象棋棋盘上一个存在的格子。坐标第一个字符是字母，第二个字符是数字。

**示例 1：**

```
输入：coordinates = "a1"
输出：false
解释：如上图棋盘所示，"a1" 坐标的格子是黑色的，所以返回 false 。
```

**示例 2：**

```
输入：coordinates = "h3"
输出：true
解释：如上图棋盘所示，"h3" 坐标的格子是白色的，所以返回 true 。
```

**示例 3：**

```
输入：coordinates = "c7"
输出：false
```

**提示：**

- `coordinates.length == 2`
- `'a' <= coordinates[0] <= 'h'`
- `'1' <= coordinates[1] <= '8'`

## English Statement

You are given `coordinates`, a string that represents the coordinates of a square of the chessboard. Below is a chessboard for your reference.

![](https://assets.leetcode.com/uploads/2021/02/19/screenshot-2021-02-20-at-22159-pm.png)

Return `true` *if the square is white, and* `false` *if the square is black*.

The coordinate will always represent a valid chessboard square. The coordinate will always have the letter first, and the number second.

**Example 1:**

```
Input: coordinates = "a1"
Output: false
Explanation: From the chessboard above, the square with coordinates "a1" is black, so return false.
```

**Example 2:**

```
Input: coordinates = "h3"
Output: true
Explanation: From the chessboard above, the square with coordinates "h3" is white, so return true.
```

**Example 3:**

```
Input: coordinates = "c7"
Output: false
```

**Constraints:**

- `coordinates.length == 2`
- `'a' <= coordinates[0] <= 'h'`
- `'1' <= coordinates[1] <= '8'`

## Hints

- Convert the coordinates to (x, y) - that is, "a1" is (1, 1), "d7" is (4, 7).
- Try add the numbers together and look for a pattern.

## Similar Questions

- [检查棋盘方格颜色是否相同](https://leetcode.cn/problems/check-if-two-chessboard-squares-have-the-same-color/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool squareIsWhite(string coordinates) {
        
    }
};
```

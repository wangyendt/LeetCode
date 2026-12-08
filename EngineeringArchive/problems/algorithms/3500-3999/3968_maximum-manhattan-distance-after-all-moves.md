---
id: "3968"
slug: "maximum-manhattan-distance-after-all-moves"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","counting"]
ac_rate: 77.74725274725274
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-manhattan-distance-after-all-moves/"
leetcode_com_url: "https://leetcode.com/problems/maximum-manhattan-distance-after-all-moves/"
---

# 3968. 移动后的最大曼哈顿距离 / Maximum Manhattan Distance After All Moves

## 中文题目

给你一个由字符 `'U'`、`'D'`、`'L'`、`'R'` 和 `'_'` 组成的字符串 `moves`。

从原点 `(0, 0)` 出发，每个字符表示二维平面上的一次移动：

- `'U'`：向上移动 1 个单位。
- `'D'`：向下移动 1 个单位。
- `'L'`：向左移动 1 个单位。
- `'R'`：向右移动 1 个单位。
- `'_'`：可以独立地替换为 `'U'`、`'D'`、`'L'` 或 `'R'` 中的任意一个字符。

返回执行完所有移动后，能够达到的距离原点的 **最大曼哈顿距离** 。

两点 `(x1, y1)` 和 `(x2, y2)` 之间的 **曼哈顿距离** 为 `|x1 - x2| + |y1 - y2|`。

**示例 1：**

**输入：** moves = "L\_D\_"

**输出：** 4

**解释：**

一种最优选择为：

- `'L'`：`(0, 0) -> (-1, 0)`
- 将 `'_'` 视为 `'D'`：`(-1, 0) -> (-1, -1)`
- `'D'`：`(-1, -1) -> (-1, -2)`
- 将 `'_'` 视为 `'L'`：`(-1, -2) -> (-2, -2)`

最终位置到原点的曼哈顿距离为 `|0 - (-2)| + |0 - (-2)| = 4`。

**示例 2：**

**输入：** moves = "U\_R"

**输出：** 3

**解释：**

一种最优选择为：

- `'U'`：`(0, 0) -> (0, 1)`
- 将 `'_'` 视为 `'U'`：`(0, 1) -> (0, 2)`
- `'R'`：`(0, 2) -> (1, 2)`

最终位置到原点的曼哈顿距离为 `|0 - 1| + |0 - 2| = 3`。

**提示：**

- `1 <= moves.length <= 105`
- `moves` 仅由 `'U'`、`'D'`、`'L'`、`'R'` 和 `'_'` 组成。

## English Statement

You are given a string `moves` consisting of the characters `'U'`, `'D'`, `'L'`, `'R'`, and `'_'`.

Starting from the origin `(0, 0)`, each character represents one move on a 2D plane:

- `'U'`: Move up by 1 unit.
- `'D'`: Move down by 1 unit.
- `'L'`: Move left by 1 unit.
- `'R'`: Move right by 1 unit.
- `'_'`: Can be independently replaced with any one of `'U'`, `'D'`, `'L'`, or `'R'`.

Return the maximum **Manhattan distance** from the origin that can be achieved after all moves have been performed.

**Example 1:**

**Input:** moves = "L\_D\_"

**Output:** 4

**Explanation:**

One optimal choice is:

- `'L'`: `(0, 0) -> (-1, 0)`
- `'_'` treated as `'D'`: `(-1, 0) -> (-1, -1)`
- `'D'`: `(-1, -1) -> (-1, -2)`
- `'_'` treated as `'L'`: `(-1, -2) -> (-2, -2)`

The final Manhattan distance from the origin is `|0 - (-2)| + |0 - (-2)| = 4`.

**Example 2:**

**Input:** moves = "U\_R"

**Output:** 3

**Explanation:**

One optimal choice is:

- `'U'`: `(0, 0) -> (0, 1)`
- `'_'` treated as `'U'`: `(0, 1) -> (0, 2)`
- `'R'`: `(0, 2) -> (1, 2)`

The final Manhattan distance from the origin is `|0 - 1| + |0 - 2| = 3`.

**Constraints:**

- `1 <= moves.length <= 105`
- `moves` consists of only `'U'`, `'D'`, `'L'`, `'R'`, and `'_'`.

## Hints

- Count the net horizontal movement, net vertical movement, and the number of underscores.
- Without underscores, the final distance is `abs(x) + abs(y)`.
- Each underscore can always be chosen to increase the final Manhattan distance by 1, so add the number of underscores to the fixed-move distance.

## Similar Questions

- [K 次修改后的最大曼哈顿距离](https://leetcode.cn/problems/maximum-manhattan-distance-after-k-changes/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxDistance(self, moves: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDistance(string moves) {
        
    }
};
```

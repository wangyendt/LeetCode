---
id: "2833"
slug: "furthest-point-from-origin"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","counting"]
ac_rate: 83.14532697600497
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/furthest-point-from-origin/"
leetcode_com_url: "https://leetcode.com/problems/furthest-point-from-origin/"
---

# 2833. 距离原点最远的点 / Furthest Point From Origin

## 中文题目

给你一个长度为 `n` 的字符串 `moves` ，该字符串仅由字符 `'L'`、`'R'` 和 `'_'` 组成。字符串表示你在一条原点为 `0` 的数轴上的若干次移动。

你的初始位置就在原点（`0`），第 `i` 次移动过程中，你可以根据对应字符选择移动方向：

- 如果 `moves[i] = 'L'` 或 `moves[i] = '_'` ，可以选择向左移动一个单位距离
- 如果 `moves[i] = 'R'` 或 `moves[i] = '_'` ，可以选择向右移动一个单位距离

返回在移动 `n` 次之后，可以到达的距离原点 **最远** 的点 **到原点的距离**。

**示例 1：**

```
输入：moves = "L_RL__R"
输出：3
解释：可以到达的距离原点 0 最远的点是 -3 ，移动的序列为 "LLRLLLR" 。
```

**示例 2：**

```
输入：moves = "_R__LL_"
输出：5
解释：可以到达的距离原点 0 最远的点是 -5 ，移动的序列为 "LRLLLLL" 。
```

**示例 3：**

```
输入：moves = "_______"
输出：7
解释：可以到达的距离原点 0 最远的点是 7 ，移动的序列为 "RRRRRRR" 。
```

**提示：**

- `1 <= moves.length == n <= 50`
- `moves` 仅由字符 `'L'`、`'R'` 和 `'_'` 组成

## English Statement

You are given a string `moves` of length `n` consisting only of characters `'L'`, `'R'`, and `'_'`. The string represents your movement on a number line starting from the origin `0`.

In the `ith` move, you can choose one of the following directions:

- move to the left if `moves[i] = 'L'` or `moves[i] = '_'`
- move to the right if `moves[i] = 'R'` or `moves[i] = '_'`

Return *the **distance from the origin** of the **furthest** point you can get to after* `n` *moves*.

**Example 1:**

```
Input: moves = "L_RL__R"
Output: 3
Explanation: The furthest point we can reach from the origin 0 is point -3 through the following sequence of moves "LLRLLLR".
```

**Example 2:**

```
Input: moves = "_R__LL_"
Output: 5
Explanation: The furthest point we can reach from the origin 0 is point -5 through the following sequence of moves "LRLLLLL".
```

**Example 3:**

```
Input: moves = "_______"
Output: 7
Explanation: The furthest point we can reach from the origin 0 is point 7 through the following sequence of moves "RRRRRRR".
```

**Constraints:**

- `1 <= moves.length == n <= 50`
- `moves` consists only of characters `'L'`, `'R'` and `'_'`.

## Hints

- In an optimal answer, all occurrences of `'_’` will be replaced with the **same** character.
- Replace all characters of `'_’` with the character that occurs the most.

## Similar Questions

- [机器人能否返回原点](https://leetcode.cn/problems/robot-return-to-origin/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int furthestDistanceFromOrigin(string moves) {
        
    }
};
```

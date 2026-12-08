---
id: "3449"
slug: "maximize-the-minimum-game-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search"]
ac_rate: 35.200150347679006
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-minimum-game-score/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-minimum-game-score/"
---

# 3449. 最大化游戏分数的最小值 / Maximize the Minimum Game Score

## 中文题目

给你一个长度为 `n` 的数组 `points` 和一个整数 `m` 。同时有另外一个长度为 `n` 的数组 `gameScore` ，其中 `gameScore[i]` 表示第 `i` 个游戏得到的分数。一开始对于所有的 `i` 都有 `gameScore[i] == 0` 。

你开始于下标 -1 处，该下标在数组以外（在下标 0 前面一个位置）。你可以执行 **至多** `m` 次操作，每一次操作中，你可以执行以下两个操作之一：

- 将下标增加 1 ，同时将 `points[i]` 添加到 `gameScore[i]` 。
- 将下标减少 1 ，同时将 `points[i]` 添加到 `gameScore[i]` 。

**注意**，在第一次移动以后，下标必须始终保持在数组范围以内。

请你返回 **至多** `m` 次操作以后，`gameScore` 里面最小值 **最大** 为多少。

**示例 1：**

**输入：**points = \[2,4\], m = 3

**输出：**4

**解释：**

一开始，下标 `i = -1` 且 `gameScore = [0, 0]`.

| 移动 | 下标 | gameScore |
| --- | --- | --- |
| 增加 `i` | 0 | `[2, 0]` |
| 增加 `i` | 1 | `[2, 4]` |
| 减少 `i` | 0 | `[4, 4]` |

`gameScore` 中的最小值为 4 ，这是所有方案中可以得到的最大值，所以返回 4 。

**示例 2：**

**输入：**points = \[1,2,3\], m = 5

**输出：**2

**解释：**

一开始，下标 `i = -1` 且 `gameScore = [0, 0, 0]` 。

| 移动 | 下标 | gameScore |
| --- | --- | --- |
| 增加 `i` | 0 | `[1, 0, 0]` |
| 增加 `i` | 1 | `[1, 2, 0]` |
| 减少 `i` | 0 | `[2, 2, 0]` |
| 增加 `i` | 1 | `[2, 4, 0]` |
| 增加 `i` | 2 | `[2, 4, 3]` |

`gameScore` 中的最小值为 2 ，这是所有方案中可以得到的最大值，所以返回 2 。

**提示：**

- `2 <= n == points.length <= 5 * 104`
- `1 <= points[i] <= 106`
- `1 <= m <= 109`

## English Statement

You are given an array `points` of size `n` and an integer `m`. There is another array `gameScore` of size `n`, where `gameScore[i]` represents the score achieved at the `ith` game. Initially, `gameScore[i] == 0` for all `i`.

You start at index -1, which is outside the array (before the first position at index 0). You can make **at most** `m` moves. In each move, you can either:

- Increase the index by 1 and add `points[i]` to `gameScore[i]`.
- Decrease the index by 1 and add `points[i]` to `gameScore[i]`.

**Note** that the index must always remain within the bounds of the array after the first move.

Return the **maximum possible minimum** value in `gameScore` after **at most** `m` moves.

**Example 1:**

**Input:** points = \[2,4\], m = 3

**Output:** 4

**Explanation:**

Initially, index `i = -1` and `gameScore = [0, 0]`.

| Move | Index | gameScore |
| --- | --- | --- |
| Increase `i` | 0 | `[2, 0]` |
| Increase `i` | 1 | `[2, 4]` |
| Decrease `i` | 0 | `[4, 4]` |

The minimum value in `gameScore` is 4, and this is the maximum possible minimum among all configurations. Hence, 4 is the output.

**Example 2:**

**Input:** points = \[1,2,3\], m = 5

**Output:** 2

**Explanation:**

Initially, index `i = -1` and `gameScore = [0, 0, 0]`.

| Move | Index | gameScore |
| --- | --- | --- |
| Increase `i` | 0 | `[1, 0, 0]` |
| Increase `i` | 1 | `[1, 2, 0]` |
| Decrease `i` | 0 | `[2, 2, 0]` |
| Increase `i` | 1 | `[2, 4, 0]` |
| Increase `i` | 2 | `[2, 4, 3]` |

The minimum value in `gameScore` is 2, and this is the maximum possible minimum among all configurations. Hence, 2 is the output.

**Constraints:**

- `2 <= n == points.length <= 5 * 104`
- `1 <= points[i] <= 106`
- `1 <= m <= 109`

## Hints

- Can we use binary search?
- What happens if you fix the game score as x?
- We should go from i to (i + 1) back and forth, making the value for each index i (from left to right) no less than x.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, points: List[int], m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(vector<int>& points, int m) {
        
    }
};
```

---
id: "3363"
slug: "find-the-maximum-number-of-fruits-collected"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 61.460348162475825
likes: 38
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-number-of-fruits-collected/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-number-of-fruits-collected/"
---

# 3363. 最多可收集的水果数目 / Find the Maximum Number of Fruits Collected

## 中文题目

有一个游戏，游戏由 `n x n` 个房间网格状排布组成。

给你一个大小为 `n x n` 的二维整数数组 `fruits` ，其中 `fruits[i][j]` 表示房间 `(i, j)` 中的水果数目。有三个小朋友 **一开始** 分别从角落房间 `(0, 0)` ，`(0, n - 1)` 和 `(n - 1, 0)` 出发。

每一位小朋友都会 **恰好** 移动 `n - 1` 次，并到达房间 `(n - 1, n - 1)` ：

- 从 `(0, 0)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达 `(i + 1, j + 1)` ，`(i + 1, j)` 和 `(i, j + 1)` 房间之一（如果存在）。
- 从 `(0, n - 1)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达房间 `(i + 1, j - 1)` ，`(i + 1, j)` 和 `(i + 1, j + 1)` 房间之一（如果存在）。
- 从 `(n - 1, 0)` 出发的小朋友每次移动从房间 `(i, j)` 出发，可以到达房间 `(i - 1, j + 1)` ，`(i, j + 1)` 和 `(i + 1, j + 1)` 房间之一（如果存在）。

当一个小朋友到达一个房间时，会把这个房间里所有的水果都收集起来。如果有两个或者更多小朋友进入同一个房间，只有一个小朋友能收集这个房间的水果。当小朋友离开一个房间时，这个房间里不会再有水果。

请你返回三个小朋友总共 **最多** 可以收集多少个水果。

**示例 1：**

**输入：**fruits = \[\[1,2,3,4\],\[5,6,8,7\],\[9,10,11,12\],\[13,14,15,16\]\]

**输出：**100

**解释：**

![](https://assets.leetcode.com/uploads/2025/08/07/clideo_editor_d0b446db9ba448e1a3fcdd0eecdb58d0-ezgifcom-crop.gif)

这个例子中：

- 第 1 个小朋友（绿色）的移动路径为 `(0,0) -> (1,1) -> (2,2) -> (3, 3)` 。
- 第 2 个小朋友（红色）的移动路径为 `(0,3) -> (1,2) -> (2,3) -> (3, 3)` 。
- 第 3 个小朋友（蓝色）的移动路径为 `(3,0) -> (3,1) -> (3,2) -> (3, 3)` 。

他们总共能收集 `1 + 6 + 11 + 16 + 4 + 8 + 12 + 13 + 14 + 15 = 100` 个水果。

**示例 2：**

**输入：**fruits = \[\[1,1\],\[1,1\]\]

**输出：**4

**解释：**

这个例子中：

- 第 1 个小朋友移动路径为 `(0,0) -> (1,1)` 。
- 第 2 个小朋友移动路径为 `(0,1) -> (1,1)` 。
- 第 3 个小朋友移动路径为 `(1,0) -> (1,1)` 。

他们总共能收集 `1 + 1 + 1 + 1 = 4` 个水果。

**提示：**

- `2 <= n == fruits.length == fruits[i].length <= 1000`
- `0 <= fruits[i][j] <= 1000`

## English Statement

There is a game dungeon comprised of `n x n` rooms arranged in a grid.

You are given a 2D array `fruits` of size `n x n`, where `fruits[i][j]` represents the number of fruits in the room `(i, j)`. Three children will play in the game dungeon, with **initial** positions at the corner rooms `(0, 0)`, `(0, n - 1)`, and `(n - 1, 0)`.

The children will make **exactly** `n - 1` moves according to the following rules to reach the room `(n - 1, n - 1)`:

- The child starting from `(0, 0)` must move from their current room `(i, j)` to one of the rooms `(i + 1, j + 1)`, `(i + 1, j)`, and `(i, j + 1)` if the target room exists.
- The child starting from `(0, n - 1)` must move from their current room `(i, j)` to one of the rooms `(i + 1, j - 1)`, `(i + 1, j)`, and `(i + 1, j + 1)` if the target room exists.
- The child starting from `(n - 1, 0)` must move from their current room `(i, j)` to one of the rooms `(i - 1, j + 1)`, `(i, j + 1)`, and `(i + 1, j + 1)` if the target room exists.

When a child enters a room, they will collect all the fruits there. If two or more children enter the same room, only one child will collect the fruits, and the room will be emptied after they leave.

Return the **maximum** number of fruits the children can collect from the dungeon.

**Example 1:**

**Input:** fruits = \[\[1,2,3,4\],\[5,6,8,7\],\[9,10,11,12\],\[13,14,15,16\]\]

**Output:** 100

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/08/07/clideo_editor_d0b446db9ba448e1a3fcdd0eecdb58d0-ezgifcom-crop.gif)

In this example:

- The 1<sup>st</sup> child (green) moves on the path `(0,0) -> (1,1) -> (2,2) -> (3, 3)`.
- The 2<sup>nd</sup> child (red) moves on the path `(0,3) -> (1,2) -> (2,3) -> (3, 3)`.
- The 3<sup>rd</sup> child (blue) moves on the path `(3,0) -> (3,1) -> (3,2) -> (3, 3)`.

In total they collect `1 + 6 + 11 + 16 + 4 + 8 + 12 + 13 + 14 + 15 = 100` fruits.

**Example 2:**

**Input:** fruits = \[\[1,1\],\[1,1\]\]

**Output:** 4

**Explanation:**

In this example:

- The 1<sup>st</sup> child moves on the path `(0,0) -> (1,1)`.
- The 2<sup>nd</sup> child moves on the path `(0,1) -> (1,1)`.
- The 3<sup>rd</sup> child moves on the path `(1,0) -> (1,1)`.

In total they collect `1 + 1 + 1 + 1 = 4` fruits.

**Constraints:**

- `2 <= n == fruits.length == fruits[i].length <= 1000`
- `0 <= fruits[i][j] <= 1000`

## Hints

- The child at `(0, 0)` has only one possible path.
- The other two children won’t intersect its path.
- Use Dynamic Programming.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxCollectedFruits(self, fruits: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxCollectedFruits(vector<vector<int>>& fruits) {
        
    }
};
```

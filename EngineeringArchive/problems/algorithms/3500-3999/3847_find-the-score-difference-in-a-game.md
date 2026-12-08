---
id: "3847"
slug: "find-the-score-difference-in-a-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 80.6083650190114
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-score-difference-in-a-game/"
leetcode_com_url: "https://leetcode.com/problems/find-the-score-difference-in-a-game/"
---

# 3847. 计算比赛分数差 / Find the Score Difference in a Game

## 中文题目

给你一个整数数组 `nums`，其中 `nums[i]` 表示在第 `i` 场比赛中获得的分数。

**恰好** 有两位玩家。初始时，第一位玩家为 **主动玩家**，第二位玩家为 **被动玩家**。

**按顺序** 将下述规则应用于每场比赛 `i`：

- 如果 `nums[i]` 是奇数，主动玩家和被动玩家互换角色。
- 在每第 6 场比赛（即比赛索引为 `5, 11, 17, ...` 的比赛中），主动玩家和被动玩家互换角色。
- 主动玩家参与第 `i` 场比赛，并获得 `nums[i]` 分。

返回 **分数差**，即第一位玩家的 **总分** 减去第二位玩家的 **总分** 。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** 0

**解释：**​​​​​​​

- 第 0 场比赛：分数为奇数，第二位玩家成为主动玩家，获得 `nums[0] = 1` 分。
- 第 1 场比赛：没有交换角色。第二位玩家获得 `nums[1] = 2` 分。
- 第 2 场比赛：分数为奇数，第一位玩家成为主动玩家，获得 `nums[2] = 3` 分。
- 分数差为 `3 - 3 = 0`。

**示例 2：**

**输入：** nums = \[2,4,2,1,2,1\]

**输出：** 4

**解释：**

- 第 0 到第 2 场比赛：第一位玩家获得 `2 + 4 + 2 = 8` 分。
- 第 3 场比赛：分数为奇数，第二位玩家成为主动玩家，获得 `nums[3] = 1` 分。
- 第 4 场比赛：第二位玩家获得 `nums[4] = 2` 分。
- 第 5 场比赛：分数为奇数，玩家互换角色。由于这是第 6 场比赛，玩家再次互换角色。第二位玩家获得 `nums[5] = 1` 分。
- 分数差为 `8 - 4 = 4`。

**示例 3：**

**输入：** nums = \[1\]

**输出：** -1

**解释：**

- 第 0 场比赛：分数为奇数，第二位玩家成为主动玩家，获得 `nums[0] = 1` 分。
- 分数差为 `0 - 1 = -1`。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums`, where `nums[i]` represents the points scored in the `ith` game.

There are **exactly** two players. Initially, the first player is **active** and the second player is **inactive**.

The following rules apply **sequentially** for each game `i`:

- If `nums[i]` is odd, the active and inactive players swap roles.
- In every 6th game (that is, game indices `5, 11, 17, ...`), the active and inactive players swap roles.
- The active player plays the `ith` game and gains `nums[i]` points.

Return the **score difference**, defined as the first player's **total** score **minus** the second player's **total** score.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 0

**Explanation:**​​​​​​​

- Game 0: Since the points are odd, the second player becomes active and gains `nums[0] = 1` point.
- Game 1: No swap occurs. The second player gains `nums[1] = 2` points.
- Game 2: Since the points are odd, the first player becomes active and gains `nums[2] = 3` points.
- The score difference is `3 - 3 = 0`.

**Example 2:**

**Input:** nums = \[2,4,2,1,2,1\]

**Output:** 4

**Explanation:**

- Games 0 to 2: The first player gains `2 + 4 + 2 = 8` points.
- Game 3: Since the points are odd, the second player is now active and gains `nums[3] = 1` point.
- Game 4: The second player gains `nums[4] = 2` points.
- Game 5: Since the points are odd, the players swap roles. Then, because this is the 6th game, the players swap again. The second player gains `nums[5] = 1` point.
- The score difference is `8 - 4 = 4`.

**Example 3:**

**Input:** nums = \[1\]

**Output:** -1

**Explanation:**

- Game 0: Since the points are odd, the second player is now active and gains `nums[0] = 1` point.
- The score difference is `0 - 1 = -1`.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def scoreDifference(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int scoreDifference(vector<int>& nums) {
        
    }
};
```

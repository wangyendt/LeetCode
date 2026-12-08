---
id: "789"
slug: "escape-the-ghosts"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 68.77948501699919
likes: 127
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/escape-the-ghosts/"
leetcode_com_url: "https://leetcode.com/problems/escape-the-ghosts/"
---

# 789. 逃脱阻碍者 / Escape The Ghosts

## 中文题目

你在进行一个简化版的吃豆人游戏。你从 `[0, 0]` 点开始出发，你的目的地是 `target = [xtarget, ytarget]` 。地图上有一些阻碍者，以数组 `ghosts` 给出，第 `i` 个阻碍者从 `ghosts[i] = [xi, yi]` 出发。所有输入均为 **整数坐标** 。

每一回合，你和阻碍者们可以同时向东，西，南，北四个方向移动，每次可以移动到距离原位置 **1 个单位** 的新位置。当然，也可以选择 **不动** 。所有动作 **同时** 发生。

如果你可以在任何阻碍者抓住你 **之前** 到达目的地（阻碍者可以采取任意行动方式），则被视为逃脱成功。如果你和阻碍者 **同时** 到达了一个位置（包括目的地） **都不算** 是逃脱成功。

如果不管阻碍者怎么移动都可以成功逃脱时，输出 `true` ；否则，输出 `false` 。

**示例 1：**

```
输入：ghosts = [[1,0],[0,3]], target = [0,1]
输出：true
解释：你可以直接一步到达目的地 (0,1) ，在 (1, 0) 或者 (0, 3) 位置的阻碍者都不可能抓住你。 
```

**示例 2：**

```
输入：ghosts = [[1,0]], target = [2,0]
输出：false
解释：你需要走到位于 (2, 0) 的目的地，但是在 (1, 0) 的阻碍者位于你和目的地之间。 
```

**示例 3：**

```
输入：ghosts = [[2,0]], target = [1,0]
输出：false
解释：阻碍者可以和你同时达到目的地。 
```

**提示：**

- `1 <= ghosts.length <= 100`
- `ghosts[i].length == 2`
- `-104 <= xi, yi <= 104`
- 同一位置可能有 **多个阻碍者** 。
- `target.length == 2`
- `-104 <= xtarget, ytarget <= 104`

## English Statement

You are playing a simplified PAC-MAN game on an infinite 2-D grid. You start at the point `[0, 0]`, and you are given a destination point `target = [xtarget, ytarget]` that you are trying to get to. There are several ghosts on the map with their starting positions given as a 2D array `ghosts`, where `ghosts[i] = [xi, yi]` represents the starting position of the `ith` ghost. All inputs are **integral coordinates**.

Each turn, you and all the ghosts may independently choose to either **move 1 unit** in any of the four cardinal directions: north, east, south, or west, or **stay still**. All actions happen **simultaneously**.

You escape if and only if you can reach the target **before** any ghost reaches you. If you reach any square (including the target) at the **same time** as a ghost, it **does not** count as an escape.

Return `true` *if it is possible to escape regardless of how the ghosts move, otherwise return* `false`*.*

**Example 1:**

```
Input: ghosts = [[1,0],[0,3]], target = [0,1]
Output: true
Explanation: You can reach the destination (0, 1) after 1 turn, while the ghosts located at (1, 0) and (0, 3) cannot catch up with you.
```

**Example 2:**

```
Input: ghosts = [[1,0]], target = [2,0]
Output: false
Explanation: You need to reach the destination (2, 0), but the ghost at (1, 0) lies between you and the destination.
```

**Example 3:**

```
Input: ghosts = [[2,0]], target = [1,0]
Output: false
Explanation: The ghost can reach the target at the same time as you.
```

**Constraints:**

- `1 <= ghosts.length <= 100`
- `ghosts[i].length == 2`
- `-104 <= xi, yi <= 104`
- There can be **multiple ghosts** in the same location.
- `target.length == 2`
- `-104 <= xtarget, ytarget <= 104`

## Hints

_No hints available._

## Similar Questions

- [猫和老鼠 II](https://leetcode.cn/problems/cat-and-mouse-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def escapeGhosts(self, ghosts: list[list[int]], target: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool escapeGhosts(vector<vector<int>>& ghosts, vector<int>& target) {
        
    }
};
```

---
id: "3964"
slug: "minimum-lights-to-illuminate-a-road"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 50.28493894165536
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-lights-to-illuminate-a-road/"
leetcode_com_url: "https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/"
---

# 3964. 照亮道路的最少灯泡数 / Minimum Lights to Illuminate a Road

## 中文题目

给你一个长度为 `n` 的整数数组 `lights`，表示一条路上从 0 到 `n - 1` 有 `n` 个位置。

对于每个位置 `i`：

- 如果 `lights[i] = v`，其中 `v > 0`，则在位置 `i` 有一个正常工作的灯泡，它 **照亮** 从 `max(0, i - v)` 到 `min(n - 1, i + v)`（包含边界）的每个位置。
- 如果 `lights[i] = 0`，则在位置 `i` 没有正常工作的灯泡。

如果一个位置被 **至少** 一个正常工作的灯泡照亮，则该位置是 **可见的** 。

你可以在 **任意** 位置安装 **额外的** 灯泡。每个安装在位置 `j` 的额外灯泡将**照亮**从 `max(0, j - 1)` 到 `min(n - 1, j + 1)`（包含边界）的位置。

返回使路上 **每个** 位置都可见所需安装的最少额外灯泡数量。

**示例 1：**

**输入：** lights = \[0,0,0,0\]

**输出：** 2

**解释：**

一种最优放置方案是：

- 在位置 1 安装一个额外的灯泡，照亮位置 `[0, 1, 2]`。
- 在位置 3 安装一个额外的灯泡，照亮位置 `[2, 3]`。

因此，所需的最少额外灯泡数量为 2。

**示例 2：**

**输入：** lights = \[0,0,0,2,0\]

**输出：** 1

**解释：**

- 因为 `lights[3] = 2`，所以位置 3 正常工作的灯泡照亮了位置 `[1, 2, 3, 4]`。
- 在位置 1 安装一个额外的灯泡照亮了位置 `[0, 1, 2]`，使每个位置都可见。
- 因此，所需的最少额外灯泡数量为 1。

**提示：**

- `1 <= n == lights.length <= 105`
- `0 <= lights[i] <= n`

## English Statement

You are given an integer array `lights` of length `n`, representing positions 0 through `n - 1` on a road.

For each position `i`:

- If `lights[i] = v`, where `v > 0`, there is a working bulb at position `i` that **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`, inclusive.
- If `lights[i] = 0`, there is no working bulb at position `i`.

A position is **visible** if it is illuminated by **at least** one working bulb.

You may install **additional** bulbs at **any** positions. Each additional bulb installed at position `j` **illuminates** positions from `max(0, j - 1)` to `min(n - 1, j + 1)`, inclusive.

Return the minimum number of additional bulbs required to make **every** position on the road visible.

**Example 1:**

**Input:** lights = \[0,0,0,0\]

**Output:** 2

**Explanation:**

One optimal placement is:

- Install an additional bulb at position 1, illuminating positions `[0, 1, 2]`.
- Install an additional bulb at position 3, illuminating positions `[2, 3]`.

Therefore, the minimum number of additional bulbs required is 2.

**Example 2:**

**Input:** lights = \[0,0,0,2,0\]

**Output:** 1

**Explanation:**

- Since `lights[3] = 2`, the working bulb at position 3 illuminates positions `[1, 2, 3, 4]`.
- Installing an additional bulb at position 1 illuminates positions `[0, 1, 2]`, making every position visible.
- Therefore, the minimum number of additional bulbs required is 1.

**Constraints:**

- `1 <= n == lights.length <= 105`
- `0 <= lights[i] <= n`

## Hints

- First mark all positions already visible from the existing working bulbs.
- Then scan the road from left to right. Whenever you find the first invisible position `i`, install a new bulb as far right as possible while still covering `i`.
- Since each additional bulb covers distance 1, the best position is usually `i + 1`, unless it goes out of bounds. After placing it, skip all positions it covers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minLights(self, lights: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLights(vector<int>& lights) {
        
    }
};
```

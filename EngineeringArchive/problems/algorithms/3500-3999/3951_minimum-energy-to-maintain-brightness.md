---
id: "3951"
slug: "minimum-energy-to-maintain-brightness"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 54.61811722912966
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-energy-to-maintain-brightness/"
leetcode_com_url: "https://leetcode.com/problems/minimum-energy-to-maintain-brightness/"
---

# 3951. 维持亮度的最小总能量 / Minimum Energy to Maintain Brightness

## 中文题目

给你一个整数 `n`，表示有 `n` 个灯泡排成一排，下标从 0 到 `n - 1`。

同时给你一个整数 `brightness` 和一个二维整数数组 `intervals`，其中 `intervals[i] = [starti, endi]` 表示一个 **闭** 时间区间，在该时间区间内 **必须** 满足照明要求。

在每个时间单位，每个灯泡都可以独立地开启或关闭。开启的灯泡会 **照亮** 其自身的位置及其 **相邻** 的位置（如果存在）。

某个单位时间的 **总照明度** 是被 **照亮** 的位置数量。每个位置 **至多** 只计算 **一次**。

对于一个单位时间，如果它被 `intervals` 中 **至少** 一个时间区间覆盖，那么这个单位时间内 **总照明度** 必须 **至少** 为 `brightness`。如果一个单位时间没有被任何时间区间覆盖，那么所有灯泡可以保持关闭。一个单位时间内开启的一个灯泡消耗 1 单位的能量。

返回一个整数，表示所需的 **最小** 总能量。

**示例 1：**

**输入：** n = 5, brightness = 5, intervals = \[\[6,12\]\]

**输出：** 14

**解释：**

- 开启位于位置 1 和 4 的灯泡。
- 当前序列状态：`0 1 0 0 1.`
- 全部 5 个位置都被照亮，因此达到了要求的亮度。
- 有效区间长度为 `12 - 6 + 1 = 7`，因此总能量为 `2 * 7 = 14`。

**示例 2：**

**输入：** n = 2, brightness = 1, intervals = \[\[0,0\],\[2,2\]\]

**输出：** 2

**解释：**

- 在每个有效区间开启一个灯泡。
- 每个区间长度为 1，因此总有效时间为 `1 + 1 = 2`。
- 总能量为 `1 * 2 = 2`。

**示例 3：**

**输入：** n = 4, brightness = 2, intervals = \[\[1,3\],\[2,4\]\]

**输出：** 4

**解释：**

- 开启一个灯泡。它可以照亮至少 2 个位置。
- 有效区间有重叠，因此总有效时间是 `[1,4]` 的长度，即 4。
- 总能量为 `1 * 4 = 4`。

**提示：**

- `1 <= n <= 106`
- `1 <= brightness <= n`
- `1 <= intervals.length <= 105`
- `intervals[i] == [starti, endi]`
- `0 <= starti <= endi <= 109`

## English Statement

You are given an integer `n`, representing `n` light bulbs arranged in a line and indexed from 0 to `n - 1`.

You are also given an integer `brightness` and a 2D integer array `intervals`, where `intervals[i] = [starti, endi]` represents an **inclusive** time interval during which the lighting requirement **must** be satisfied.

At each time unit, every bulb can independently be either on or off. A bulb that is on **illuminates** its own position and its **adjacent** positions, if they exist.

The **total illumination** at a time unit is the number of **illuminated** positions. Each position is counted **at most once**.

For every integer time unit covered by **at least** one interval in `intervals`, the **total illumination** must be **at least** `brightness`. At time units not covered by any interval, all bulbs may remain off. Each bulb that is on consumes 1 unit of energy for that time unit.

Return an integer denoting the **minimum** total energy required.

**Example 1:**

**Input:** n = 5, brightness = 5, intervals = \[\[6,12\]\]

**Output:** 14

**Explanation:**

- Turn on the light bulbs at positions 1 and 4.
- Current state of line: `0 1 0 0 1`.
- All 5 positions are illuminated, so the required brightness is reached.
- The active interval has length `12 - 6 + 1 = 7`, so the total energy is `2 * 7 = 14`.

**Example 2:**

**Input:** n = 2, brightness = 1, intervals = \[\[0,0\],\[2,2\]\]

**Output:** 2

**Explanation:**

- Turn on one light bulb during each active interval.
- Each interval has length 1, so the total active time is `1 + 1 = 2`.
- The total energy is `1 * 2 = 2`.

**Example 3:**

**Input:** n = 4, brightness = 2, intervals = \[\[1,3\],\[2,4\]\]

**Output:** 4

**Explanation:**

- Turn on one light bulb. It can illuminate at least 2 positions.
- The active intervals overlap, so the total active time is the length of `[1,4]`, which is 4.
- The total energy is `1 * 4 = 4`.

**Constraints:**

- `1 <= n <= 106`
- `1 <= brightness <= n`
- `1 <= intervals.length <= 105`
- `intervals[i] == [starti, endi]`
- `0 <= starti <= endi <= 109`

## Hints

- The actual bulb configuration does not depend on the time unit, only on the required brightness.
- First compute the minimum number of bulbs needed to illuminate at least brightness positions on a line of length `n`.
- One bulb can illuminate at most 3 positions, except near the boundaries. So the answer is essentially `ceil(brightness / 3)`.
- Merge all overlapping intervals to compute the total number of active time units.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minEnergy(self, n: int, brightness: int, intervals: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minEnergy(int n, int brightness, vector<vector<int>>& intervals) {
        
    }
};
```

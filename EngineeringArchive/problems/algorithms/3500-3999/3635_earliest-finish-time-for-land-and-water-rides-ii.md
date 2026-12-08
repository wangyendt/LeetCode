---
id: "3635"
slug: "earliest-finish-time-for-land-and-water-rides-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","binary-search","sorting"]
ac_rate: 72.59666313559322
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/earliest-finish-time-for-land-and-water-rides-ii/"
leetcode_com_url: "https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/"
---

# 3635. 最早完成陆地和水上游乐设施的时间 II / Earliest Finish Time for Land and Water Rides II

## 中文题目

给你两种类别的游乐园项目：**陆地游乐设施** 和 **水上游乐设施**。

- **陆地游乐设施**

  - `landStartTime[i]` – 第 `i` 个陆地游乐设施最早可以开始的时间。
  - `landDuration[i]` – 第 `i` 个陆地游乐设施持续的时间。
- **水上游乐设施**

  - `waterStartTime[j]` – 第 `j` 个水上游乐设施最早可以开始的时间。
  - `waterDuration[j]` – 第 `j` 个水上游乐设施持续的时间。

一位游客必须从 **每个** 类别中体验 **恰好****一个** 游乐设施，顺序 **不限** 。

- 游乐设施可以在其开放时间开始，或 **之后任意时间** 开始。
- 如果一个游乐设施在时间 `t` 开始，它将在时间 `t + duration` 结束。
- 完成一个游乐设施后，游客可以立即乘坐另一个（如果它已经开放），或者等待它开放。

返回游客完成这两个游乐设施的 **最早可能时间** 。

**示例 1:**

**输入：**landStartTime = \[2,8\], landDuration = \[4,1\], waterStartTime = \[6\], waterDuration = \[3\]

**输出：**9

**解释：**

- 方案 A（陆地游乐设施 0 → 水上游乐设施 0）：

  - 在时间 `landStartTime[0] = 2` 开始陆地游乐设施 0。在 `2 + landDuration[0] = 6` 结束。
  - 水上游乐设施 0 在时间 `waterStartTime[0] = 6` 开放。立即在时间 `6` 开始，在 `6 + waterDuration[0] = 9` 结束。
- 方案 B（水上游乐设施 0 → 陆地游乐设施 1）：

  - 在时间 `waterStartTime[0] = 6` 开始水上游乐设施 0。在 `6 + waterDuration[0] = 9` 结束。
  - 陆地游乐设施 1 在 `landStartTime[1] = 8` 开放。在时间 `9` 开始，在 `9 + landDuration[1] = 10` 结束。
- 方案 C（陆地游乐设施 1 → 水上游乐设施 0）：

  - 在时间 `landStartTime[1] = 8` 开始陆地游乐设施 1。在 `8 + landDuration[1] = 9` 结束。
  - 水上游乐设施 0 在 `waterStartTime[0] = 6` 开放。在时间 `9` 开始，在 `9 + waterDuration[0] = 12` 结束。
- 方案 D（水上游乐设施 0 → 陆地游乐设施 0）：

  - 在时间 `waterStartTime[0] = 6` 开始水上游乐设施 0。在 `6 + waterDuration[0] = 9` 结束。
  - 陆地游乐设施 0 在 `landStartTime[0] = 2` 开放。在时间 `9` 开始，在 `9 + landDuration[0] = 13` 结束。

方案 A 提供了最早的结束时间 9。

**示例 2:**

**输入：**landStartTime = \[5\], landDuration = \[3\], waterStartTime = \[1\], waterDuration = \[10\]

**输出：**14

**解释：**

- 方案 A（水上游乐设施 0 → 陆地游乐设施 0）：

  - 在时间 `waterStartTime[0] = 1` 开始水上游乐设施 0。在 `1 + waterDuration[0] = 11` 结束。
  - 陆地游乐设施 0 在 `landStartTime[0] = 5` 开放。立即在时间 `11` 开始，在 `11 + landDuration[0] = 14` 结束。
- 方案 B（陆地游乐设施 0 → 水上游乐设施 0）：

  - 在时间 `landStartTime[0] = 5` 开始陆地游乐设施 0。在 `5 + landDuration[0] = 8` 结束。
  - 水上游乐设施 0 在 `waterStartTime[0] = 1` 开放。立即在时间 `8` 开始，在 `8 + waterDuration[0] = 18` 结束。

方案 A 提供了最早的结束时间 14。

**提示:**

- `1 <= n, m <= 5 * 104`
- `landStartTime.length == landDuration.length == n`
- `waterStartTime.length == waterDuration.length == m`
- `1 <= landStartTime[i], landDuration[i], waterStartTime[j], waterDuration[j] <= 105`

## English Statement

You are given two categories of theme park attractions: **land rides** and **water rides**.

- **Land rides**

  - `landStartTime[i]` – the earliest time the `ith` land ride can be boarded.
  - `landDuration[i]` – how long the `ith` land ride lasts.
- **Water rides**

  - `waterStartTime[j]` – the earliest time the `jth` water ride can be boarded.
  - `waterDuration[j]` – how long the `jth` water ride lasts.

A tourist must experience **exactly one** ride from **each** category, in **either order**.

- A ride may be started at its opening time or **any later moment**.
- If a ride is started at time `t`, it finishes at time `t + duration`.
- Immediately after finishing one ride the tourist may board the other (if it is already open) or wait until it opens.

Return the **earliest possible time** at which the tourist can finish both rides.

**Example 1:**

**Input:** landStartTime = \[2,8\], landDuration = \[4,1\], waterStartTime = \[6\], waterDuration = \[3\]

**Output:** 9

**Explanation:**​​​​​​​

- Plan A (land ride 0 → water ride 0):

  - Start land ride 0 at time `landStartTime[0] = 2`. Finish at `2 + landDuration[0] = 6`.
  - Water ride 0 opens at time `waterStartTime[0] = 6`. Start immediately at `6`, finish at `6 + waterDuration[0] = 9`.
- Plan B (water ride 0 → land ride 1):

  - Start water ride 0 at time `waterStartTime[0] = 6`. Finish at `6 + waterDuration[0] = 9`.
  - Land ride 1 opens at `landStartTime[1] = 8`. Start at time `9`, finish at `9 + landDuration[1] = 10`.
- Plan C (land ride 1 → water ride 0):

  - Start land ride 1 at time `landStartTime[1] = 8`. Finish at `8 + landDuration[1] = 9`.
  - Water ride 0 opened at `waterStartTime[0] = 6`. Start at time `9`, finish at `9 + waterDuration[0] = 12`.
- Plan D (water ride 0 → land ride 0):

  - Start water ride 0 at time `waterStartTime[0] = 6`. Finish at `6 + waterDuration[0] = 9`.
  - Land ride 0 opened at `landStartTime[0] = 2`. Start at time `9`, finish at `9 + landDuration[0] = 13`.

Plan A gives the earliest finish time of 9.

**Example 2:**

**Input:** landStartTime = \[5\], landDuration = \[3\], waterStartTime = \[1\], waterDuration = \[10\]

**Output:** 14

**Explanation:**​​​​​​​

- Plan A (water ride 0 → land ride 0):

  - Start water ride 0 at time `waterStartTime[0] = 1`. Finish at `1 + waterDuration[0] = 11`.
  - Land ride 0 opened at `landStartTime[0] = 5`. Start immediately at `11` and finish at `11 + landDuration[0] = 14`.
- Plan B (land ride 0 → water ride 0):

  - Start land ride 0 at time `landStartTime[0] = 5`. Finish at `5 + landDuration[0] = 8`.
  - Water ride 0 opened at `waterStartTime[0] = 1`. Start immediately at `8` and finish at `8 + waterDuration[0] = 18`.

Plan A provides the earliest finish time of 14.**​​​​​​​**

**Constraints:**

- `1 <= n, m <= 5 * 104`
- `landStartTime.length == landDuration.length == n`
- `waterStartTime.length == waterDuration.length == m`
- `1 <= landStartTime[i], landDuration[i], waterStartTime[j], waterDuration[j] <= 105`

## Hints

- Sort each ride list by opening time and build a prefix minimum of ride durations and a suffix minimum of ride finish times (`start + duration`).
- Try both orders, land then water and water then land. For each ride in the first list compute `finish1 = start1 + duration1`.
- Binary‑search the second list (sorted by `start`) to split rides into those with `start <= finish1` and those with `start > finish1`. Use the prefix minimum duration on the early group to get an earliest finish of `finish1 + minDuration` and the suffix minimum finish time on the late group.
- For each pairing take the smaller finish time and track the overall minimum.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int earliestFinishTime(vector<int>& landStartTime, vector<int>& landDuration, vector<int>& waterStartTime, vector<int>& waterDuration) {
        
    }
};
```

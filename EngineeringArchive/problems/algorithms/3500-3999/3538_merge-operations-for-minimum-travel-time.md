---
id: "3538"
slug: "merge-operations-for-minimum-travel-time"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 51.84952978056426
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/merge-operations-for-minimum-travel-time/"
leetcode_com_url: "https://leetcode.com/problems/merge-operations-for-minimum-travel-time/"
---

# 3538. 合并得到最小旅行时间 / Merge Operations for Minimum Travel Time

## 中文题目

给你一个长度为 `l` 公里的直路，一个整数 `n`，一个整数 `k` 和 **两个** 长度为 `n` 的整数数组 `position` 和 `time` 。

数组 `position` 列出了路标的位置（单位：公里），并且是 **严格** 升序排列的（其中 `position[0] = 0` 且 `position[n - 1] = l`）。

每个 `time[i]` 表示从 `position[i]` 到 `position[i + 1]` 之间行驶 1 公里所需的时间（单位：分钟）。

你 **必须** 执行 **恰好** `k` 次合并操作。在一次合并中，你可以选择两个相邻的路标，下标为 `i` 和 `i + 1`（其中 `i > 0` 且 `i + 1 < n`），并且：

- 更新索引为 `i + 1` 的路标，使其时间变为 `time[i] + time[i + 1]`。
- 删除索引为 `i` 的路标。

返回经过 **恰好** `k` 次合并后从 0 到 `l` 的 **最小****总****旅行时间**（单位：分钟）。

**示例 1:**

**输入:** l = 10, n = 4, k = 1, position = \[0,3,8,10\], time = \[5,8,3,6\]

**输出:** 62

**解释:**

- 合并下标为 1 和 2 的路标。删除下标为 1 的路标，并将下标为 2 的路标的时间更新为 `8 + 3 = 11`。
- 合并后：

  - `position` 数组：`[0, 8, 10]`
  - `time` 数组：`[5, 11, 6]`
  - 
- | 路段 | 距离（公里） | 每公里时间（分钟） | 路段旅行时间（分钟） |
  | --- | --- | --- | --- |
  | 0 → 8 | 8 | 5 | 8 × 5 = 40 |
  | 8 → 10 | 2 | 11 | 2 × 11 = 22 |
- 总旅行时间：`40 + 22 = 62` ，这是执行 1 次合并后的最小时间。

**示例 2:**

**输入:** l = 5, n = 5, k = 1, position = \[0,1,2,3,5\], time = \[8,3,9,3,3\]

**输出:** 34

**解释:**

- 合并下标为 1 和 2 的路标。删除下标为 1 的路标，并将下标为 2 的路标的时间更新为 `3 + 9 = 12`。
- 合并后：

  - `position` 数组：`[0, 2, 3, 5]`
  - `time` 数组：`[8, 12, 3, 3]`
  - 
- | 路段 | 距离（公里） | 每公里时间（分钟） | 路段旅行时间（分钟） |
  | --- | --- | --- | --- |
  | 0 → 2 | 2 | 8 | 2 × 8 = 16 |
  | 2 → 3 | 1 | 12 | 1 × 12 = 12 |
  | 3 → 5 | 2 | 3 | 2 × 3 = 6 |
- 总旅行时间：`16 + 12 + 6 = 34` ，这是执行 1 次合并后的最小时间。

**提示:**

- `1 <= l <= 105`
- `2 <= n <= min(l + 1, 50)`
- `0 <= k <= min(n - 2, 10)`
- `position.length == n`
- `position[0] = 0` 和 `position[n - 1] = l`
- `position` 是严格升序排列的。
- `time.length == n`
- `1 <= time[i] <= 100​`
- `1 <= sum(time) <= 100`​​​​​​

## English Statement

You are given a straight road of length `l` km, an integer `n`, an integer `k`**,** and **two** integer arrays, `position` and `time`, each of length `n`.

The array `position` lists the positions (in km) of signs in **strictly** increasing order (with `position[0] = 0` and `position[n - 1] = l`).

Each `time[i]` represents the time (in minutes) required to travel 1 km between `position[i]` and `position[i + 1]`.

You **must** perform **exactly** `k` merge operations. In one merge, you can choose any **two** adjacent signs at indices `i` and `i + 1` (with `i > 0` and `i + 1 < n`) and:

- Update the sign at index `i + 1` so that its time becomes `time[i] + time[i + 1]`.
- Remove the sign at index `i`.

Return the **minimum** **total** **travel time** (in minutes) to travel from 0 to `l` after **exactly** `k` merges.

**Example 1:**

**Input:** l = 10, n = 4, k = 1, position = \[0,3,8,10\], time = \[5,8,3,6\]

**Output:** 62

**Explanation:**

- Merge the signs at indices 1 and 2. Remove the sign at index 1, and change the time at index 2 to `8 + 3 = 11`.
- After the merge:

  - `position` array: `[0, 8, 10]`
  - `time` array: `[5, 11, 6]`
  - 
- | Segment | Distance (km) | Time per km (min) | Segment Travel Time (min) |
  | --- | --- | --- | --- |
  | 0 → 8 | 8 | 5 | 8 × 5 = 40 |
  | 8 → 10 | 2 | 11 | 2 × 11 = 22 |
- Total Travel Time: `40 + 22 = 62`, which is the minimum possible time after exactly 1 merge.

**Example 2:**

**Input:** l = 5, n = 5, k = 1, position = \[0,1,2,3,5\], time = \[8,3,9,3,3\]

**Output:** 34

**Explanation:**

- Merge the signs at indices 1 and 2. Remove the sign at index 1, and change the time at index 2 to `3 + 9 = 12`.
- After the merge:

  - `position` array: `[0, 2, 3, 5]`
  - `time` array: `[8, 12, 3, 3]`
  - 
- | Segment | Distance (km) | Time per km (min) | Segment Travel Time (min) |
  | --- | --- | --- | --- |
  | 0 → 2 | 2 | 8 | 2 × 8 = 16 |
  | 2 → 3 | 1 | 12 | 1 × 12 = 12 |
  | 3 → 5 | 2 | 3 | 2 × 3 = 6 |
- Total Travel Time: `16 + 12 + 6 = 34`**,** which is the minimum possible time after exactly 1 merge.

**Constraints:**

- `1 <= l <= 105`
- `2 <= n <= min(l + 1, 50)`
- `0 <= k <= min(n - 2, 10)`
- `position.length == n`
- `position[0] = 0` and `position[n - 1] = l`
- `position` is sorted in strictly increasing order.
- `time.length == n`
- `1 <= time[i] <= 100​`
- `1 <= sum(time) <= 100`​​​​​​

## Hints

- Use dynamic programming.
- After `k` merges, you’ll have `n-k` signs left.
- Define `DP[i][j][s]` as the minimum travel time for positions `0..i` when `i` is kept, `j` deletions are done overall, and `s` consecutive deletions occurred immediately before `i`.
- Update the DP by either merging (increment `s` and `j`) or not merging (reset `s`) and adding the appropriate travel time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTravelTime(self, l: int, n: int, k: int, position: List[int], time: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minTravelTime(int l, int n, int k, vector<int>& position, vector<int>& time) {
        
    }
};
```

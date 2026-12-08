---
id: "3733"
slug: "minimum-time-to-complete-all-deliveries"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 44.7970479704797
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-complete-all-deliveries/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-complete-all-deliveries/"
---

# 3733. 完成所有送货任务的最少时间 / Minimum Time to Complete All Deliveries

## 中文题目

给你两个大小为 2 的整数数组：`d = [d1, d2]` 和 `r = [r1, r2]`。

两架送货无人机负责完成特定数量的送货任务。无人机 `i` 必须完成 `di` 次送货。

每次送货花费 **正好** 一小时，并且在任何给定小时内 **只有一架** 无人机可以送货。

此外，两架无人机都需要在特定时间间隔进行充电，在此期间它们不能送货。无人机 `i` 必须每 `ri` 小时充电一次（即在 `ri` 的倍数小时进行充电）。

返回完成所有送货所需的 **最小** 总时间（以小时为单位）的整数。

**示例 1:**

**输入:** d = \[3,1\], r = \[2,3\]

**输出:** 5

**解释:**

- 第一架无人机在第 1、3、5 小时送货（在第 2、4 小时充电）。
- 第二架无人机在第 2 小时送货（在第 3 小时充电）。

**示例 2:**

**输入:** d = \[1,3\], r = \[2,2\]

**输出:** 7

**解释:**

- 第一架无人机在第 3 小时送货（在第 2、4、6 小时充电）。
- 第二架无人机在第 1、5、7 小时送货（在第 2、4、6 小时充电）。

**示例 3:**

**输入:** d = \[2,1\], r = \[3,4\]

**输出:** 3

**解释:**

- 第一架无人机在第 1、2 小时送货（在第 3 小时充电）。
- 第二架无人机在第 3 小时送货。

**提示:**

- `d = [d1, d2]`
- `1 <= di <= 109`
- `r = [r1, r2]`
- `2 <= ri <= 3 * 104`

## English Statement

You are given two integer arrays of size 2: `d = [d1, d2]` and `r = [r1, r2]`.

Two delivery drones are tasked with completing a specific number of deliveries. Drone `i` must complete `di` deliveries.

Each delivery takes **exactly** one hour and **only one** drone can make a delivery at any given hour.

Additionally, both drones require recharging at specific intervals during which they cannot make deliveries. Drone `i` must recharge every `ri` hours (i.e. at hours that are multiples of `ri`).

Return an integer denoting the **minimum** total time (in hours) required to complete all deliveries.

**Example 1:**

**Input:** d = \[3,1\], r = \[2,3\]

**Output:** 5

**Explanation:**

- The first drone delivers at hours 1, 3, 5 (recharges at hours 2, 4).
- The second drone delivers at hour 2 (recharges at hour 3).

**Example 2:**

**Input:** d = \[1,3\], r = \[2,2\]

**Output:** 7

**Explanation:**

- The first drone delivers at hour 3 (recharges at hours 2, 4, 6).
- The second drone delivers at hours 1, 5, 7 (recharges at hours 2, 4, 6).

**Example 3:**

**Input:** d = \[2,1\], r = \[3,4\]

**Output:** 3

**Explanation:**

- The first drone delivers at hours 1, 2 (recharges at hour 3).
- The second drone delivers at hour 3.

**Constraints:**

- `d = [d1, d2]`
- `1 <= di <= 109`
- `r = [r1, r2]`
- `2 <= ri <= 3 * 104`

## Hints

- Use binary search on the total time `T`.
- At hours divisible by `lcm(r1, r2)`, both drones are recharging (unavailable).
- For a fixed `T`, recharge counts are `floor(T / r1)` and `floor(T / r2)`.
- Available hours: `c1 = T - floor(T / r1)`, `c2 = T - floor(T / r2)`; shared hours = `T - floor(T / r1) - floor(T / r2) + floor(T / lcm(r1,r2))`.
- Assign each drone its exclusive/available hours first; remaining deliveries must fit into the `shared` hours.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumTime(self, d: List[int], r: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumTime(vector<int>& d, vector<int>& r) {
        
    }
};
```

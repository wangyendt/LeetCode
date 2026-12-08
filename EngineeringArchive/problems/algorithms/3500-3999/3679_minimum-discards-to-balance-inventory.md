---
id: "3679"
slug: "minimum-discards-to-balance-inventory"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting","sliding-window","simulation"]
ac_rate: 39.47374220420036
likes: 55
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-discards-to-balance-inventory/"
leetcode_com_url: "https://leetcode.com/problems/minimum-discards-to-balance-inventory/"
---

# 3679. 使库存平衡的最少丢弃次数 /  Minimum Discards to Balance Inventory

## 中文题目

给你两个整数 `w` 和 `m`，以及一个整数数组 `arrivals`，其中 `arrivals[i]` 表示第 `i` 天到达的物品类型（天数从 **1 开始编号**）。

物品的管理遵循以下规则：

- 每个到达的物品可以被 **保留** 或 **丢弃** ，物品只能在到达当天被丢弃。
- 对于每一天 `i`，考虑天数范围为 `[max(1, i - w + 1), i]`（也就是直到第 `i` 天为止最近的 `w` 天）：

  - 对于 **任何** 这样的时间窗口，在被保留的到达物品中，每种类型最多只能出现 `m` 次。
  - 如果在第 `i` 天保留该到达物品会导致其类型在该窗口中出现次数 **超过** `m` 次，那么该物品必须被丢弃。

返回为满足每个 `w` 天的窗口中每种类型最多出现 `m` 次，**最少** 需要丢弃的物品数量。

**示例 1：**

**输入：** arrivals = \[1,2,1,3,1\], w = 4, m = 2

**输出：** 0

**解释：**

- 第 1 天，物品 1 到达；窗口中该类型不超过 `m` 次，因此保留。
- 第 2 天，物品 2 到达；第 1 到第 2 天的窗口是可以接受的。
- 第 3 天，物品 1 到达，窗口 `[1, 2, 1]` 中物品 1 出现两次，符合限制。
- 第 4 天，物品 3 到达，窗口 `[1, 2, 1, 3]` 中物品 1 出现两次，仍符合。
- 第 5 天，物品 1 到达，窗口 `[2, 1, 3, 1]` 中物品 1 出现两次，依然有效。

没有任何物品被丢弃，因此返回 0。

**示例 2：**

**输入：** arrivals = \[1,2,3,3,3,4\], w = 3, m = 2

**输出：** 1

**解释：**

- 第 1 天，物品 1 到达。我们保留它。
- 第 2 天，物品 2 到达，窗口 `[1, 2]` 是可以的。
- 第 3 天，物品 3 到达，窗口 `[1, 2, 3]` 中物品 3 出现一次。
- 第 4 天，物品 3 到达，窗口 `[2, 3, 3]` 中物品 3 出现两次，允许。
- 第 5 天，物品 3 到达，窗口 `[3, 3, 3]` 中物品 3 出现三次，超过限制，因此该物品必须被丢弃。
- 第 6 天，物品 4 到达，窗口 `[3, 4]` 是可以的。

第 5 天的物品 3 被丢弃，这是最少必须丢弃的数量，因此返回 1。

**提示：**

- `1 <= arrivals.length <= 105`
- `1 <= arrivals[i] <= 105`
- `1 <= w <= arrivals.length`
- `1 <= m <= w`

## English Statement

You are given two integers `w` and `m`, and an integer array `arrivals`, where `arrivals[i]` is the type of item arriving on day `i` (days are **1-indexed**).

Items are managed according to the following rules:

- Each arrival may be **kept** or **discarded**; an item may only be discarded on its arrival day.
- For each day `i`, consider the window of days `[max(1, i - w + 1), i]` (the `w` most recent days up to day `i`):

  - For **any** such window, each item type may appear **at most** `m` times among kept arrivals whose arrival day lies in that window.
  - If keeping the arrival on day `i` would cause its type to appear **more than** `m` times in the window, that arrival **must** be discarded.

Return the **minimum** number of arrivals to be discarded so that every `w`-day window contains at most `m` occurrences of each type.

**Example 1:**

**Input:** arrivals = \[1,2,1,3,1\], w = 4, m = 2

**Output:** 0

**Explanation:**

- On day 1, Item 1 arrives; the window contains no more than `m` occurrences of this type, so we keep it.
- On day 2, Item 2 arrives; the window of days 1 - 2 is fine.
- On day 3, Item 1 arrives, window `[1, 2, 1]` has item 1 twice, within limit.
- On day 4, Item 3 arrives, window `[1, 2, 1, 3]` has item 1 twice, allowed.
- On day 5, Item 1 arrives, window `[2, 1, 3, 1]` has item 1 twice, still valid.

There are no discarded items, so return 0.

**Example 2:**

**Input:** arrivals = \[1,2,3,3,3,4\], w = 3, m = 2

**Output:** 1

**Explanation:**

- On day 1, Item 1 arrives. We keep it.
- On day 2, Item 2 arrives, window `[1, 2]` is fine.
- On day 3, Item 3 arrives, window `[1, 2, 3]` has item 3 once.
- On day 4, Item 3 arrives, window `[2, 3, 3]` has item 3 twice, allowed.
- On day 5, Item 3 arrives, window `[3, 3, 3]` has item 3 three times, exceeds limit, so the arrival must be discarded.
- On day 6, Item 4 arrives, window `[3, 4]` is fine.

Item 3 on day 5 is discarded, and this is the minimum number of arrivals to discard, so return 1.

**Constraints:**

- `1 <= arrivals.length <= 105`
- `1 <= arrivals[i] <= 105`
- `1 <= w <= arrivals.length`
- `1 <= m <= w`

## Hints

- Use a sliding window of up to `w` days with two pointers `left` and `right` to represent the current interval.
- Maintain a hash map `cnt` from item type to its current count in the window. When you advance `right` to day `i`, do `cnt[arrivals[i]]++`.
- If the window size exceeds `w` (i.e. `right - left + 1 > w`), shrink it by doing `cnt[arrivals[left]]--` and then `left++`.
- After each increment, check if `cnt[arrivals[right]] > m`. If so, we must discard the current arrival.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minArrivalsToDiscard(self, arrivals: List[int], w: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minArrivalsToDiscard(vector<int>& arrivals, int w, int m) {
        
    }
};
```

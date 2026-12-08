---
id: "4127"
slug: "maximum-billboard-revenue"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 42.348906986712386
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-billboard-revenue/"
leetcode_com_url: "https://leetcode.com/problems/maximum-billboard-revenue/"
---

# 4127. 最大广告牌收益 / Maximum Billboard Revenue

## 中文题目

给你一个 **严格递增** 的整数数组 `positions`，其中 `positions[i]` 是城市 `i` 在一条直线上的位置，以及一个整数数组 `revenue`，其中 `revenue[i]` 是在城市 `i` 建造普通广告牌所能获得的收益。

同时给你两个整数 `gap` 和 `boost`。

你可以在每个城市 **最多** 建造一个广告牌。任意两个广告牌之间的距离必须 **至少** 为 `gap`，其中城市 `i` 和城市 `j` 之间的距离为 `abs(positions[i] - positions[j])`。

你 **最多** 可以将其中一个建造的广告牌设为 **数字广告牌** 。在城市 `i` 的数字广告牌可以获得 `boost * revenue[i]` 的收益，而不是 `revenue[i]`，但它与任何其他广告牌之间的距离必须 **至少** 为 `2 * gap`。

返回所能获得的 **最大** 总收益。

如果一个数组的每个元素都 **严格大于** 它 **前一个** 元素（如果存在），则称该数组是 **严格递增** 的。

**示例 1:**

**输入:** positions = \[1,5,9\], revenue = \[2,3,4\], gap = 4, boost = 2

**输出:** 10

**解释:**

- 在 `positions[2] = 9` 建造一个数字广告牌，获得收益 `boost * revenue[2] = 2 * 4 = 8`。
- 其他所有广告牌必须距离它至少 `2 * gap = 8`：

  - `positions[2] - positions[1] = 9 - 5 = 4`，小于 8，因此不在该城市建广告牌。
  - `positions[2] - positions[0] = 9 - 1 = 8`，可以建造广告牌。
- 在 `positions[0] = 1` 建造一个普通广告牌，获得收益 `revenue[0] = 2`。
- 总收益为 `8 + 2 = 10`。

**示例 2:**

**输入:** positions = \[1,3,5\], revenue = \[2,6,3\], gap = 2, boost = 2

**输出:** 12

**解释:**

- 在 `positions[1] = 3` 建造一个数字广告牌，获得收益 `boost * revenue[1] = 2 * 6 = 12`。
- 其他所有广告牌必须距离它至少 `2 * gap = 4`：

  - `positions[1] - positions[0] = 3 - 1 = 2`，小于 4，因此不在该城市建广告牌。
  - `positions[2] - positions[1] = 5 - 3 = 2`，小于 4，因此不在该城市建广告牌。
- 总收益为 12，来自这单个广告牌。

**示例 3:**

**输入:** positions = \[1,3,5\], revenue = \[2,3,2\], gap = 2, boost = 2

**输出:** 7

**解释:**

- 在所有三个城市都建造普通广告牌，这是允许的，因为不需要数字广告牌：

  - `positions[1] - positions[0] = 3 - 1 = 2`，至少为 `gap = 2`。
  - `positions[2] - positions[1] = 5 - 3 = 2`，至少为 `gap = 2`。
- 总收益为 `2 + 3 + 2 = 7`。

**提示:**

- `1 <= positions.length == revenue.length <= 105`
- `1 <= positions[i], revenue[i] <= 105`
- `1 <= gap, boost <= 105`
- `positions` 按严格递增顺序排序

## English Statement

You are given a **strictly increasing** integer array `positions`, where `positions[i]` is the location of city `i` on a straight line, and an integer array `revenue`, where `revenue[i]` is the revenue from a normal billboard at city `i`.

You are also given two integers `gap` and `boost`.

You may build **at most** one billboard per city. Any two billboards must be **at least** `gap` apart, where the distance between cities `i` and `j` is `abs(positions[i] - positions[j])`.

You may make **at most** one of the built billboards **digital**. A digital billboard at city `i` earns `boost * revenue[i]` instead of `revenue[i]`, but must be **at least** `2 * gap` from every other billboard.

Return the **maximum** total revenue.

**Example 1:**

**Input:** positions = \[1,5,9\], revenue = \[2,3,4\], gap = 4, boost = 2

**Output:** 10

**Explanation:**

- Build a digital billboard at `positions[2] = 9`, earning `boost * revenue[2] = 2 * 4 = 8`.
- Every other billboard must be at least `2 * gap = 8` away from it:

  - `positions[2] - positions[1] = 9 - 5 = 4`, which is less than 8, so this city is not used.
  - `positions[2] - positions[0] = 9 - 1 = 8`, which is allowed.
- Build a normal billboard at `positions[0] = 1`, earning `revenue[0] = 2`.
- Total is `8 + 2 = 10`.

**Example 2:**

**Input:** positions = \[1,3,5\], revenue = \[2,6,3\], gap = 2, boost = 2

**Output:** 12

**Explanation:**

- Build a digital billboard at `positions[1] = 3`, earning `boost * revenue[1] = 2 * 6 = 12`.
- Every other billboard must be at least `2 * gap = 4` away from it:

  - `positions[1] - positions[0] = 3 - 1 = 2`, which is less than 4, so this city is not used.
  - `positions[2] - positions[1] = 5 - 3 = 2`, which is less than 4, so this city is not used.
- Total is 12, from this single billboard.

**Example 3:**

**Input:** positions = \[1,3,5\], revenue = \[2,3,2\], gap = 2, boost = 2

**Output:** 7

**Explanation:**

- Build normal billboards at all three cities, which is allowed since no digital billboard is required:

  - `positions[1] - positions[0] = 3 - 1 = 2`, which is at least `gap = 2`.
  - `positions[2] - positions[1] = 5 - 3 = 2`, which is at least `gap = 2`.
- Total is `2 + 3 + 2 = 7`.

**Constraints:**

- `1 <= positions.length == revenue.length <= 105`
- `1 <= positions[i], revenue[i] <= 105`
- `1 <= gap, boost <= 105`
- `positions` is sorted in strictly increasing order

## Hints

- First consider using only normal billboards. Use dynamic programming on prefixes, choosing whether to skip each city or build there and combine it with the best compatible prefix.
- Compute the corresponding best revenues for suffixes as well. Binary search can locate the nearest compatible boundaries.
- Fix city i as the digital billboard. Other billboards must lie at positions at most positions\[i\] - 2 \* gap or at least positions\[i\] + 2 \* gap. The best choices on these two sides are independent.
- Combine boost \* revenue\[i\] with the best allowed prefix and suffix. Try every digital city and also include the best solution with no digital billboard.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxRevenue(vector<int>& positions, vector<int>& revenue, int gap, int boost) {
        
    }
};
```

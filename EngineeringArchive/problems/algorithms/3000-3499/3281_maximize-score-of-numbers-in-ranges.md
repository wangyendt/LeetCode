---
id: "3281"
slug: "maximize-score-of-numbers-in-ranges"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","sorting"]
ac_rate: 42.09377455688466
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-score-of-numbers-in-ranges/"
leetcode_com_url: "https://leetcode.com/problems/maximize-score-of-numbers-in-ranges/"
---

# 3281. 范围内整数的最大得分 / Maximize Score of Numbers in Ranges

## 中文题目

给你一个整数数组 `start` 和一个整数 `d`，代表 `n` 个区间 `[start[i], start[i] + d]`。

你需要选择 `n` 个整数，其中第 `i` 个整数必须属于第 `i` 个区间。所选整数的 **得分** 定义为所选整数两两之间的 **最小** 绝对差。

返回所选整数的 **最大可能得分** 。

**示例 1：**

**输入：** start = \[6,0,3\], d = 2

**输出：** 4

**解释：**

可以选择整数 8, 0 和 4 获得最大可能得分，得分为 `min(|8 - 0|, |8 - 4|, |0 - 4|)`，等于 4。

**示例 2：**

**输入：** start = \[2,6,13,13\], d = 5

**输出：** 5

**解释：**

可以选择整数 2, 7, 13 和 18 获得最大可能得分，得分为 `min(|2 - 7|, |2 - 13|, |2 - 18|, |7 - 13|, |7 - 18|, |13 - 18|)`，等于 5。

**提示：**

- `2 <= start.length <= 105`
- `0 <= start[i] <= 109`
- `0 <= d <= 109`

## English Statement

You are given an array of integers `start` and an integer `d`, representing `n` intervals `[start[i], start[i] + d]`.

You are asked to choose `n` integers where the `ith` integer must belong to the `ith` interval. The **score** of the chosen integers is defined as the **minimum** absolute difference between any two integers that have been chosen.

Return the **maximum** *possible score* of the chosen integers.

**Example 1:**

**Input:** start = \[6,0,3\], d = 2

**Output:** 4

**Explanation:**

The maximum possible score can be obtained by choosing integers: 8, 0, and 4. The score of these chosen integers is `min(|8 - 0|, |8 - 4|, |0 - 4|)` which equals 4.

**Example 2:**

**Input:** start = \[2,6,13,13\], d = 5

**Output:** 5

**Explanation:**

The maximum possible score can be obtained by choosing integers: 2, 7, 13, and 18. The score of these chosen integers is `min(|2 - 7|, |2 - 13|, |2 - 18|, |7 - 13|, |7 - 18|, |13 - 18|)` which equals 5.

**Constraints:**

- `2 <= start.length <= 105`
- `0 <= start[i] <= 109`
- `0 <= d <= 109`

## Hints

- Can we use binary search here?
- Suppose that the answer is `x`. We can find a valid configuration of integers by sorting `start`, the first integer should be `start[0]`, then each subsequent integer should be the smallest one in `[start[i], start[i] + d]` that is greater than `last_chosen_value + x`.
- Binary search over `x`

## Similar Questions

- [找出第 K 小的数对距离](https://leetcode.cn/problems/find-k-th-smallest-pair-distance/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxPossibleScore(self, start: List[int], d: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPossibleScore(vector<int>& start, int d) {
        
    }
};
```

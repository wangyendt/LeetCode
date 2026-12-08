---
id: "4050"
slug: "minimum-days-to-score-exactly-n-points"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 53.41708542713568
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-days-to-score-exactly-n-points/"
leetcode_com_url: "https://leetcode.com/problems/minimum-days-to-score-exactly-n-points/"
---

# 4050. 得到恰好 N 分的最少天数 / Minimum Days to Score Exactly N Points

## 中文题目

给你一个整数 `n`，表示目标分数。

你的分数初始为 0，每天你既可以 **获得** 分数，也可以 **跳过** 。

分数是在连胜期间获得的。在连胜的第一天，你获得 1 分，第二天获得 2 分，第三天获得 3 分，依此类推。**跳过** 一天将获得 **零分** 并 **重置** 连胜，因此下一次你获得分数时，将再次从 1 开始。

返回达到 **恰好** 为 `n` 的分数所需的 **最少** 天数（包括所有跳过的天数）。

**示例 1：**

**输入：** n = 2

**输出：** 3

**解释：**

- 第 1 天：获得 1 分。分数为 1。
- 第 2 天：跳过，这会重置连胜。如果今天获得分数会加上 2 分，从而使分数超过 `n = 2`。
- 第 3 天：连胜已重置，因此获得 1 分。在 3 天内分数恰好达到 `n = 2`。

**示例 2：**

**输入：** n = 9

**输出：** 6

**解释：**

- 第 1 到 3 天：获得 1、2 和 3 分。分数为 `1 + 2 + 3 = 6`。
- 第 4 天：跳过，这会重置连胜。
- 第 5 和 6 天：获得 1 和 2 分。在 6 天内分数恰好达到 `6 + 1 + 2 = 9`。

**示例 3：**

**输入：** n = 12

**输出：** 7

**解释：**​​​​​​​

- 第 1 到 3 天：获得 1、2 和 3 分。分数为 `1 + 2 + 3 = 6`。
- 第 4 天：跳过，这会重置连胜。
- 第 5 到 7 天：获得 1、2 和 3 分。在 7 天内分数恰好达到 `6 + 1 + 2 + 3 = 12`。

**提示：**

- `1 <= n <= 105`

## English Statement

You are given an integer `n` representing a target score.

Your score starts at 0, and each day you either **earn** points or **skip**.

Points are earned during a streak. On the first day of a streak you earn 1 point, on the second day 2 points, on the third day 3 points, and so on. **Skipping** a day earns **nothing** and **resets** the streak, so the next time you earn points, you start from 1 again.

Return the **minimum** number of days, including any skipped days, needed to reach a score of **exactly** `n`.

**Example 1:**

**Input:** n = 2

**Output:** 3

**Explanation:**​​​​​​​

- Day 1: earn 1 point. Score is 1.
- Day 2: skip, which resets the streak. Earning here would add 2 points and take the score past `n = 2`.
- Day 3: the streak has reset, so earning gives 1 point. Score is exactly `n = 2` in 3 days.

**Example 2:**

**Input:** n = 9

**Output:** 6

**Explanation:**​​​​​​​

- Days 1 to 3: earn 1, 2, and 3 points. Score is `1 + 2 + 3 = 6`.
- Day 4: skip, which resets the streak.
- Days 5 and 6: earn 1 and 2 points. Score is exactly `6 + 1 + 2 = 9` in 6 days.

**Example 3:**

**Input:** n = 12

**Output:** 7

**Explanation:**​​​​​​​

- Days 1 to 3: earn 1, 2, and 3 points. Score is `1 + 2 + 3 = 6`.
- Day 4: skip, which resets the streak.
- Days 5 to 7: earn 1, 2, and 3 points. Score is exactly `6 + 1 + 2 + 3 = 12` in 7 days.

**Constraints:**

- `1 <= n <= 105`

## Hints

- A streak of length `L` earns `L * (L + 1) / 2` points. An optimal schedule has exactly one skipped day between consecutive streaks.
- Temporarily charge each streak `L + 1` days, including a skipped day after it. Use dynamic programming over the total score, treating each streak length as a reusable option with this cost.
- Subtract one from the result because no skipped day is needed after the final streak. Only `O(sqrt(n))` streak lengths need to be considered.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minDays(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDays(int n) {
        
    }
};
```

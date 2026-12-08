---
id: "2100"
slug: "find-good-days-to-rob-the-bank"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 49.05444803403987
likes: 168
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-good-days-to-rob-the-bank/"
leetcode_com_url: "https://leetcode.com/problems/find-good-days-to-rob-the-bank/"
---

# 2100. 适合野炊的日子 / Find Good Days to Rob the Bank

## 中文题目

你和朋友们准备去野炊。给你一个下标从 **0** 开始的整数数组 `security` ，其中 `security[i]` 是第 `i` 天的建议出行指数。日子从 `0` 开始编号。同时给你一个整数 `time` 。

如果第 `i` 天满足以下所有条件，我们称它为一个适合野炊的日子：

- 第 `i` 天前和后都分别至少有 `time` 天。
- 第 `i` 天前连续 `time` 天建议出行指数都是非递增的。
- 第 `i` 天后连续 `time` 天建议出行指数都是非递减的。

更正式的，第 `i` 天是一个适合野炊的日子当且仅当：`security[i - time] >= security[i - time + 1] >= ... >= security[i] <= ... <= security[i + time - 1] <= security[i + time]`.

请你返回一个数组，包含 **所有** 适合野炊的日子（下标从 **0** 开始）。返回的日子可以 **任意** 顺序排列。

**示例 1：**

```
输入：security = [5,3,3,3,5,6,2], time = 2
输出：[2,3]
解释：
第 2 天，我们有 security[0] >= security[1] >= security[2] <= security[3] <= security[4] 。
第 3 天，我们有 security[1] >= security[2] >= security[3] <= security[4] <= security[5] 。
没有其他日子符合这个条件，所以日子 2 和 3 是适合野炊的日子。
```

**示例 2：**

```
输入：security = [1,1,1,1,1], time = 0
输出：[0,1,2,3,4]
解释：
因为 time 等于 0 ，所以每一天都是适合野炊的日子，所以返回每一天。
```

**示例 3：**

```
输入：security = [1,2,3,4,5,6], time = 2
输出：[]
解释：
没有任何一天的前 2 天建议出行指数是非递增的。
所以没有适合野炊的日子，返回空数组。
```

**提示：**

- `1 <= security.length <= 105`
- `0 <= security[i], time <= 105`

## English Statement

You and a gang of thieves are planning on robbing a bank. You are given a **0-indexed** integer array `security`, where `security[i]` is the number of guards on duty on the `ith` day. The days are numbered starting from `0`. You are also given an integer `time`.

The `ith` day is a good day to rob the bank if:

- There are at least `time` days before and after the `ith` day,
- The number of guards at the bank for the `time` days **before** `i` are **non-increasing**, and
- The number of guards at the bank for the `time` days **after** `i` are **non-decreasing**.

More formally, this means day `i` is a good day to rob the bank if and only if `security[i - time] >= security[i - time + 1] >= ... >= security[i] <= ... <= security[i + time - 1] <= security[i + time]`.

Return *a list of **all** days **(0-indexed)** that are good days to rob the bank*. *The order that the days are returned in does **not** matter.*

**Example 1:**

```
Input: security = [5,3,3,3,5,6,2], time = 2
Output: [2,3]
Explanation:
On day 2, we have security[0] >= security[1] >= security[2] <= security[3] <= security[4].
On day 3, we have security[1] >= security[2] >= security[3] <= security[4] <= security[5].
No other days satisfy this condition, so days 2 and 3 are the only good days to rob the bank.
```

**Example 2:**

```
Input: security = [1,1,1,1,1], time = 0
Output: [0,1,2,3,4]
Explanation:
Since time equals 0, every day is a good day to rob the bank, so return every day.
```

**Example 3:**

```
Input: security = [1,2,3,4,5,6], time = 2
Output: []
Explanation:
No day has 2 days before it that have a non-increasing number of guards.
Thus, no day is a good day to rob the bank, so return an empty list.
```

**Constraints:**

- `1 <= security.length <= 105`
- `0 <= security[i], time <= 105`

## Hints

- The trivial solution is to check the time days before and after each day. There are a lot of repeated operations using this solution. How could we optimize this solution?
- We can use precomputation to make the solution faster.
- Use an array to store the number of days before the i<sup>th</sup> day that is non-increasing, and another array to store the number of days after the i<sup>th</sup> day that is non-decreasing.

## Similar Questions

- [非递减数列](https://leetcode.cn/problems/non-decreasing-array/) (Medium)
- [数组中的最长山脉](https://leetcode.cn/problems/longest-mountain-in-array/) (Medium)
- [山脉数组中查找目标值](https://leetcode.cn/problems/find-in-mountain-array/) (Hard)
- [最大升序子数组和](https://leetcode.cn/problems/maximum-ascending-subarray-sum/) (Easy)
- [找到所有好下标](https://leetcode.cn/problems/find-all-good-indices/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def goodDaysToRobBank(self, security: List[int], time: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> goodDaysToRobBank(vector<int>& security, int time) {
        
    }
};
```

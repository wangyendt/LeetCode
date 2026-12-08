---
id: "3184"
slug: "count-pairs-that-form-a-complete-day-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 81.41542711956387
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-pairs-that-form-a-complete-day-i/"
leetcode_com_url: "https://leetcode.com/problems/count-pairs-that-form-a-complete-day-i/"
---

# 3184. 构成整天的下标对数目 I / Count Pairs That Form a Complete Day I

## 中文题目

给你一个整数数组 `hours`，表示以 **小时** 为单位的时间，返回一个整数，表示满足 `i < j` 且 `hours[i] + hours[j]` 构成 **整天** 的下标对 `i`, `j` 的数目。

**整天** 定义为时间持续时间是 24 小时的 **整数倍** 。

例如，1 天是 24 小时，2 天是 48 小时，3 天是 72 小时，以此类推。

**示例 1：**

**输入：** hours = \[12,12,30,24,24\]

**输出：** 2

**解释：**

构成整天的下标对分别是 `(0, 1)` 和 `(3, 4)`。

**示例 2：**

**输入：** hours = \[72,48,24,3\]

**输出：** 3

**解释：**

构成整天的下标对分别是 `(0, 1)`、`(0, 2)` 和 `(1, 2)`。

**提示：**

- `1 <= hours.length <= 100`
- `1 <= hours[i] <= 109`

## English Statement

Given an integer array `hours` representing times in **hours**, return an integer denoting the number of pairs `i`, `j` where `i < j` and `hours[i] + hours[j]` forms a **complete day**.

A **complete day** is defined as a time duration that is an **exact** **multiple** of 24 hours.

For example, 1 day is 24 hours, 2 days is 48 hours, 3 days is 72 hours, and so on.

**Example 1:**

**Input:** hours = \[12,12,30,24,24\]

**Output:** 2

**Explanation:**

The pairs of indices that form a complete day are `(0, 1)` and `(3, 4)`.

**Example 2:**

**Input:** hours = \[72,48,24,3\]

**Output:** 3

**Explanation:**

The pairs of indices that form a complete day are `(0, 1)`, `(0, 2)`, and `(1, 2)`.

**Constraints:**

- `1 <= hours.length <= 100`
- `1 <= hours[i] <= 109`

## Hints

- Brute force all pairs `(i, j)` and check if they form a valid complete day. It is considered a complete day if `(hours[i] + hours[j]) % 24 == 0`.

## Similar Questions

- [检查数组对是否可以被 k 整除](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countCompleteDayPairs(self, hours: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCompleteDayPairs(vector<int>& hours) {
        
    }
};
```

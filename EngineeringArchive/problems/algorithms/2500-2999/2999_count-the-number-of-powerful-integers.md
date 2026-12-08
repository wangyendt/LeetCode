---
id: "2999"
slug: "count-the-number-of-powerful-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","dynamic-programming"]
ac_rate: 45.30515660433168
likes: 79
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-powerful-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-powerful-integers/"
---

# 2999. 统计强大整数的数目 / Count the Number of Powerful Integers

## 中文题目

给你三个整数 `start` ，`finish` 和 `limit` 。同时给你一个下标从 **0** 开始的字符串 `s` ，表示一个 **正** 整数。

如果一个 **正** 整数 `x` 末尾部分是 `s` （换句话说，`s` 是 `x` 的 **后缀**），且 `x` 中的每个数位至多是 `limit` ，那么我们称 `x` 是 **强大的** 。

请你返回区间 `[start..finish]` 内强大整数的 **总数目** 。

如果一个字符串 `x` 是 `y` 中某个下标开始（**包括** `0` ），到下标为 `y.length - 1` 结束的子字符串，那么我们称 `x` 是 `y` 的一个后缀。比方说，`25` 是 `5125` 的一个后缀，但不是 `512` 的后缀。

**示例 1：**

```
输入：start = 1, finish = 6000, limit = 4, s = "124"
输出：5
解释：区间 [1..6000] 内的强大数字为 124 ，1124 ，2124 ，3124 和 4124 。这些整数的各个数位都 <= 4 且 "124" 是它们的后缀。注意 5124 不是强大整数，因为第一个数位 5 大于 4 。
这个区间内总共只有这 5 个强大整数。
```

**示例 2：**

```
输入：start = 15, finish = 215, limit = 6, s = "10"
输出：2
解释：区间 [15..215] 内的强大整数为 110 和 210 。这些整数的各个数位都 <= 6 且 "10" 是它们的后缀。
这个区间总共只有这 2 个强大整数。
```

**示例 3：**

```
输入：start = 1000, finish = 2000, limit = 4, s = "3000"
输出：0
解释：区间 [1000..2000] 内的整数都小于 3000 ，所以 "3000" 不可能是这个区间内任何整数的后缀。
```

**提示：**

- `1 <= start <= finish <= 1015`
- `1 <= limit <= 9`
- `1 <= s.length <= floor(log10(finish)) + 1`
- `s` 数位中每个数字都小于等于 `limit` 。
- `s` 不包含任何前导 0 。

## English Statement

You are given three integers `start`, `finish`, and `limit`. You are also given a **0-indexed** string `s` representing a **positive** integer.

A **positive** integer `x` is called **powerful** if it ends with `s` (in other words, `s` is a **suffix** of `x`) and each digit in `x` is at most `limit`.

Return *the **total** number of powerful integers in the range* `[start..finish]`.

A string `x` is a suffix of a string `y` if and only if `x` is a substring of `y` that starts from some index (**including** `0`) in `y` and extends to the index `y.length - 1`. For example, `25` is a suffix of `5125` whereas `512` is not.

**Example 1:**

```
Input: start = 1, finish = 6000, limit = 4, s = "124"
Output: 5
Explanation: The powerful integers in the range [1..6000] are 124, 1124, 2124, 3124, and, 4124. All these integers have each digit <= 4, and "124" as a suffix. Note that 5124 is not a powerful integer because the first digit is 5 which is greater than 4.
It can be shown that there are only 5 powerful integers in this range.
```

**Example 2:**

```
Input: start = 15, finish = 215, limit = 6, s = "10"
Output: 2
Explanation: The powerful integers in the range [15..215] are 110 and 210. All these integers have each digit <= 6, and "10" as a suffix.
It can be shown that there are only 2 powerful integers in this range.
```

**Example 3:**

```
Input: start = 1000, finish = 2000, limit = 4, s = "3000"
Output: 0
Explanation: All integers in the range [1000..2000] are smaller than 3000, hence "3000" cannot be a suffix of any integer in this range.
```

**Constraints:**

- `1 <= start <= finish <= 1015`
- `1 <= limit <= 9`
- `1 <= s.length <= floor(log10(finish)) + 1`
- `s` only consists of numeric digits which are at most `limit`.
- `s` does not have leading zeros.

## Hints

- We can use digit DP to count powerful integers in the range `[1, x]`.
- Let `dp[i][j]` be the number of integers that have `i` digits (with allowed leading 0s) and `j` refers to the comparison between the current number and the prefix of `x`, `j == 0` if the i-digit number formed currently is identical to the leftmost `i` digits of `x`, else if `j ==1` it means the i-digit number is smaller than the leftmost `i` digits of `x`.
- The answer is `count[finish] - count[start - 1]`, where `count[i]` refers to the number of powerful integers in the range `[1..i]`.

## Similar Questions

- [强整数](https://leetcode.cn/problems/powerful-integers/) (Medium)
- [至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfPowerfulInt(self, start: int, finish: int, limit: int, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfPowerfulInt(long long start, long long finish, int limit, string s) {
        
    }
};
```

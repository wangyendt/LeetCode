---
id: "4000"
slug: "largest-integer-with-given-digit-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 60.48154933263544
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-integer-with-given-digit-sum/"
leetcode_com_url: "https://leetcode.com/problems/largest-integer-with-given-digit-sum/"
---

# 4000. 给定数位和的最大整数 / Largest Integer With Given Digit Sum

## 中文题目

给你两个非负整数 `n` 和 `s`。

返回满足下述条件的 **最大** 整数：

- 最多有 `n` 位数字。
- 其各位数字之和等于 `s` 。

如果不存在这样的整数，则返回 `-1`。

**示例 1：**

**输入：** n = 2, s = 9

**输出：** 90

**解释：**

最多由 2 位数字组成且各位数字之和为 9 的最大整数是 90。

**示例 2：**

**输入：** n = 2, s = 19

**输出：** -1

**解释：**

不存在最多由 2 位数字组成且各位数字之和为 19 的整数，因此答案为 `-1`。

**示例 3：**

**输入：** n = 5, s = 0

**输出：** 0

**解释：**

唯一一个各位数字之和为 0 的非负整数是 0。

**提示：**

- `1 <= n <= 5`
- `0 <= s <= 100`

## English Statement

You are given two non-negative integers `n` and `s`.

Return the **largest** integer that has **at most** `n` digits and whose sum of digits is `s`. If no such integer exists, return -1.

**Example 1:**

**Input:** n = 2, s = 9

**Output:** 90

**Explanation:**

The largest integer with at most 2 digits that has a sum of digits of 9 is 90.

**Example 2:**

**Input:** n = 2, s = 19

**Output:** -1

**Explanation:**

There is no integer with at most 2 digits that has a sum of digits of 19, so the answer is -1.

**Example 3:**

**Input:** n = 5, s = 0

**Output:** 0

**Explanation:**

The only non-negative integer whose digits sum to 0 is 0.

**Constraints:**

- `1 <= n <= 5`
- `0 <= s <= 100`

## Hints

- **1a (Brute Force).** Since `n <= 5`, there are at most `105` non-negative integers with at most `n` digits.
- **1b (Brute Force).** Check every integer from `0` to `10n - 1`, and keep the largest one whose digit sum is `s`.
- **2a (Greedy).** If `s > 9 * n`, no valid integer exists.
- **2b (Greedy).** To maximize the integer, assign as much of the remaining digit sum as possible to each digit from left to right.
- **2c (Greedy).** Handle `s == 0` separately: the answer is `0`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestInteger(int n, int s) {
        
    }
};
```

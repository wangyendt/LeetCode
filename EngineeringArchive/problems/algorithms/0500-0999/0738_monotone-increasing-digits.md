---
id: "738"
slug: "monotone-increasing-digits"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 51.83573383831946
likes: 555
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/monotone-increasing-digits/"
leetcode_com_url: "https://leetcode.com/problems/monotone-increasing-digits/"
---

# 738. 单调递增的数字 / Monotone Increasing Digits

## 中文题目

当且仅当每个相邻位数上的数字 `x` 和 `y` 满足 `x <= y` 时，我们称这个整数是**单调递增**的。

给定一个整数 `n` ，返回 *小于或等于 `n` 的最大数字，且数字呈 **单调递增*** 。

**示例 1:**

```
输入: n = 10
输出: 9
```

**示例 2:**

```
输入: n = 1234
输出: 1234
```

**示例 3:**

```
输入: n = 332
输出: 299
```

**提示:**

- `0 <= n <= 109`

## English Statement

An integer has **monotone increasing digits** if and only if each pair of adjacent digits `x` and `y` satisfy `x <= y`.

Given an integer `n`, return *the largest number that is less than or equal to* `n` *with **monotone increasing digits***.

**Example 1:**

```
Input: n = 10
Output: 9
```

**Example 2:**

```
Input: n = 1234
Output: 1234
```

**Example 3:**

```
Input: n = 332
Output: 299
```

**Constraints:**

- `0 <= n <= 109`

## Hints

- Build the answer digit by digit, adding the largest possible one that would make the number still less than or equal to N.

## Similar Questions

- [移掉 K 位数字](https://leetcode.cn/problems/remove-k-digits/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int monotoneIncreasingDigits(int n) {
        
    }
};
```

---
id: "2457"
slug: "minimum-addition-to-make-integer-beautiful"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 40.64013676512489
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-addition-to-make-integer-beautiful/"
leetcode_com_url: "https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/"
---

# 2457. 美丽整数的最小增量 / Minimum Addition to Make Integer Beautiful

## 中文题目

给你两个正整数 `n` 和 `target` 。

如果某个整数每一位上的数字相加小于或等于 `target` ，则认为这个整数是一个 **美丽整数** 。

找出并返回满足 `n + x` 是 **美丽整数** 的最小非负整数 `x` 。生成的输入保证总可以使 `n` 变成一个美丽整数。

**示例 1：**

```
输入：n = 16, target = 6
输出：4
解释：最初，n 是 16 ，且其每一位数字的和是 1 + 6 = 7 。在加 4 之后，n 变为 20 且每一位数字的和变成 2 + 0 = 2 。可以证明无法加上一个小于 4 的非负整数使 n 变成一个美丽整数。
```

**示例 2：**

```
输入：n = 467, target = 6
输出：33
解释：最初，n 是 467 ，且其每一位数字的和是 4 + 6 + 7 = 17 。在加 33 之后，n 变为 500 且每一位数字的和变成 5 + 0 + 0 = 5 。可以证明无法加上一个小于 33 的非负整数使 n 变成一个美丽整数。
```

**示例 3：**

```
输入：n = 1, target = 1
输出：0
解释：最初，n 是 1 ，且其每一位数字的和是 1 ，已经小于等于 target 。
```

**提示：**

- `1 <= n <= 1012`
- `1 <= target <= 150`
- 生成的输入保证总可以使 `n` 变成一个美丽整数。

## English Statement

You are given two positive integers `n` and `target`.

An integer is considered **beautiful** if the sum of its digits is less than or equal to `target`.

Return the *minimum **non-negative** integer* `x` *such that* `n + x` *is beautiful*. The input will be generated such that it is always possible to make `n` beautiful.

**Example 1:**

```
Input: n = 16, target = 6
Output: 4
Explanation: Initially n is 16 and its digit sum is 1 + 6 = 7. After adding 4, n becomes 20 and digit sum becomes 2 + 0 = 2. It can be shown that we can not make n beautiful with adding non-negative integer less than 4.
```

**Example 2:**

```
Input: n = 467, target = 6
Output: 33
Explanation: Initially n is 467 and its digit sum is 4 + 6 + 7 = 17. After adding 33, n becomes 500 and digit sum becomes 5 + 0 + 0 = 5. It can be shown that we can not make n beautiful with adding non-negative integer less than 33.
```

**Example 3:**

```
Input: n = 1, target = 1
Output: 0
Explanation: Initially n is 1 and its digit sum is 1, which is already smaller than or equal to target.
```

**Constraints:**

- `1 <= n <= 1012`
- `1 <= target <= 150`
- The input will be generated such that it is always possible to make `n` beautiful.

## Hints

- Think about each digit independently.
- Turn the rightmost non-zero digit to zero until the digit sum is greater than target.

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def makeIntegerBeautiful(self, n: int, target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long makeIntegerBeautiful(long long n, int target) {
        
    }
};
```

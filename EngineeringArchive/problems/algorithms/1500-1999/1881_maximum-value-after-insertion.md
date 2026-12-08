---
id: "1881"
slug: "maximum-value-after-insertion"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 40.224084301402904
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-after-insertion/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-after-insertion/"
---

# 1881. 插入后的最大值 / Maximum Value after Insertion

## 中文题目

给你一个非常大的整数 `n` 和一个整数数字 `x` ，大整数 `n` 用一个字符串表示。`n` 中每一位数字和数字 `x` 都处于闭区间 `[1, 9]` 中，且 `n` 可能表示一个 **负数** 。

你打算通过在 `n` 的十进制表示的任意位置插入 `x` 来 **最大化** `n` 的 **数值** ​​​​​​。但 **不能** 在负号的左边插入 `x` 。

- 例如，如果 `n = 73` 且 `x = 6` ，那么最佳方案是将 `6` 插入 `7` 和 `3` 之间，使 `n = 763` 。
- 如果 `n = -55` 且 `x = 2` ，那么最佳方案是将 `2` 插在第一个 `5` 之前，使 `n = -255` 。

返回插入操作后，用字符串表示的 `n` 的最大值。

**示例 1：**

```
输入：n = "99", x = 9
输出："999"
解释：不管在哪里插入 9 ，结果都是相同的。
```

**示例 2：**

```
输入：n = "-13", x = 2
输出："-123"
解释：向 n 中插入 x 可以得到 -213、-123 或者 -132 ，三者中最大的是 -123 。
```

**提示：**

- `1 <= n.length <= 105`
- `1 <= x <= 9`
- `n`​​​ 中每一位的数字都在闭区间 `[1, 9]` 中。
- `n` 代表一个有效的整数。
- 当 `n` 表示负数时，将会以字符 `'-'` 开始。

## English Statement

You are given a very large integer `n`, represented as a string,​​​​​​ and an integer digit `x`. The digits in `n` and the digit `x` are in the **inclusive** range `[1, 9]`, and `n` may represent a **negative** number.

You want to **maximize** `n`**'s numerical value** by inserting `x` anywhere in the decimal representation of `n`​​​​​​. You **cannot** insert `x` to the left of the negative sign.

- For example, if `n = 73` and `x = 6`, it would be best to insert it between `7` and `3`, making `n = 763`.
- If `n = -55` and `x = 2`, it would be best to insert it before the first `5`, making `n = -255`.

Return *a string representing the **maximum** value of* `n`*​​​​​​ after the insertion*.

**Example 1:**

```
Input: n = "99", x = 9
Output: "999"
Explanation: The result is the same regardless of where you insert 9.
```

**Example 2:**

```
Input: n = "-13", x = 2
Output: "-123"
Explanation: You can make n one of {-213, -123, -132}, and the largest of those three is -123.
```

**Constraints:**

- `1 <= n.length <= 105`
- `1 <= x <= 9`
- The digits in `n`​​​ are in the range `[1, 9]`.
- `n` is a valid representation of an integer.
- In the case of a negative `n`,​​​​​​ it will begin with `'-'`.

## Hints

- Note that if the number is negative it's the same as positive but you look for the minimum instead.
- In the case of maximum, if s\[i\] < x it's optimal that x is put before s\[i\].
- In the case of minimum, if s\[i\] > x it's optimal that x is put before s\[i\].

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, n: str, x: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string maxValue(string n, int x) {
        
    }
};
```

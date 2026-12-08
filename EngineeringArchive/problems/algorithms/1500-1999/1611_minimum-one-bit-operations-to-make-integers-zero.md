---
id: "1611"
slug: "minimum-one-bit-operations-to-make-integers-zero"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","recursion","memoization","math","dynamic-programming"]
ac_rate: 72.14303575893973
likes: 101
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-one-bit-operations-to-make-integers-zero/"
leetcode_com_url: "https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero/"
---

# 1611. 使整数变为 0 的最少操作次数 / Minimum One Bit Operations to Make Integers Zero

## 中文题目

给你一个整数 `n`，你需要重复执行多次下述操作将其转换为 `0` ：

- 翻转 `n` 的二进制表示中最右侧位（第 `0` 位）。
- 如果二进制表示中的第 `(i-1)` 位为 `1` 且从第 `(i-2)` 位到第 `0` 位都为 `0`，则翻转 `n` 的二进制表示中的第 `i` 位。

返回将 `n` 转换为 `0` 的最小操作次数。

**示例 1：**

```
输入：n = 3
输出：2
解释：3 的二进制表示为 "11"
"11" -> "01" ，执行的是第 2 种操作，因为第 0 位为 1 。
"01" -> "00" ，执行的是第 1 种操作。
```

**示例 2：**

```
输入：n = 6
输出：4
解释：6 的二进制表示为 "110".
"110" -> "010" ，执行的是第 2 种操作，因为第 1 位为 1 ，第 0 到 0 位为 0 。
"010" -> "011" ，执行的是第 1 种操作。
"011" -> "001" ，执行的是第 2 种操作，因为第 0 位为 1 。
"001" -> "000" ，执行的是第 1 种操作。
```

**提示：**

- `0 <= n <= 109`

## English Statement

Given an integer `n`, you must transform it into `0` using the following operations any number of times:

- Change the rightmost (`0th`) bit in the binary representation of `n`.
- Change the `ith` bit in the binary representation of `n` if the `(i-1)th` bit is set to `1` and the `(i-2)th` through `0th` bits are set to `0`.

Return *the minimum number of operations to transform* `n` *into* `0`*.*

**Example 1:**

```
Input: n = 3
Output: 2
Explanation: The binary representation of 3 is "11".
"11" -> "01" with the 2nd operation since the 0th bit is 1.
"01" -> "00" with the 1st operation.
```

**Example 2:**

```
Input: n = 6
Output: 4
Explanation: The binary representation of 6 is "110".
"110" -> "010" with the 2nd operation since the 1st bit is 1 and 0th through 0th bits are 0.
"010" -> "011" with the 1st operation.
"011" -> "001" with the 2nd operation since the 0th bit is 1.
"001" -> "000" with the 1st operation.
```

**Constraints:**

- `0 <= n <= 109`

## Hints

- The fastest way to convert n to zero is to remove all set bits starting from the leftmost one. Try some simple examples to learn the rule of how many steps are needed to remove one set bit.
- consider n=2^k case first, then solve for all n.

## Similar Questions

- [使数组连续的最少操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-continuous/) (Hard)
- [执行逐位运算使字符串相等](https://leetcode.cn/problems/apply-bitwise-operations-to-make-strings-equal/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumOneBitOperations(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOneBitOperations(int n) {
        
    }
};
```

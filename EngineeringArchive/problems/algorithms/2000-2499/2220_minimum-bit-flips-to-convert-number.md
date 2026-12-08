---
id: "2220"
slug: "minimum-bit-flips-to-convert-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 85.37284894837477
likes: 37
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-bit-flips-to-convert-number/"
leetcode_com_url: "https://leetcode.com/problems/minimum-bit-flips-to-convert-number/"
---

# 2220. 转换数字的最少位翻转次数 / Minimum Bit Flips to Convert Number

## 中文题目

一次 **位翻转** 定义为将数字 `x` 二进制中的一个位进行 **翻转** 操作，即将 `0` 变成 `1` ，或者将 `1` 变成 `0` 。

- 比方说，`x = 7` ，二进制表示为 `111` ，我们可以选择任意一个位（包含没有显示的前导 0 ）并进行翻转。比方说我们可以翻转最右边一位得到 `110` ，或者翻转右边起第二位得到 `101` ，或者翻转右边起第五位（这一位是前导 0 ）得到 `10111` 等等。

给你两个整数 `start` 和 `goal` ，请你返回将 `start` 转变成 `goal` 的 **最少位翻转** 次数。

**示例 1：**

```
输入：start = 10, goal = 7
输出：3
解释：10 和 7 的二进制表示分别为 1010 和 0111 。我们可以通过 3 步将 10 转变成 7 ：
- 翻转右边起第一位得到：1010 -> 1011 。
- 翻转右边起第三位：1011 -> 1111 。
- 翻转右边起第四位：1111 -> 0111 。
我们无法在 3 步内将 10 转变成 7 。所以我们返回 3 。
```

**示例 2：**

```
输入：start = 3, goal = 4
输出：3
解释：3 和 4 的二进制表示分别为 011 和 100 。我们可以通过 3 步将 3 转变成 4 ：
- 翻转右边起第一位：011 -> 010 。
- 翻转右边起第二位：010 -> 000 。
- 翻转右边起第三位：000 -> 100 。
我们无法在 3 步内将 3 变成 4 。所以我们返回 3 。
```

**提示：**

- `0 <= start, goal <= 109`

**注意：**本题与 [461. 汉明距离](https://leetcode.cn/problems/hamming-distance/) 相同。

## English Statement

A **bit flip** of a number `x` is choosing a bit in the binary representation of `x` and **flipping** it from either `0` to `1` or `1` to `0`.

- For example, for `x = 7`, the binary representation is `111` and we may choose any bit (including any leading zeros not shown) and flip it. We can flip the first bit from the right to get `110`, flip the second bit from the right to get `101`, flip the fifth bit from the right (a leading zero) to get `10111`, etc.

Given two integers `start` and `goal`, return *the **minimum** number of **bit flips** to convert* `start` *to* `goal`.

**Example 1:**

```
Input: start = 10, goal = 7
Output: 3
Explanation: The binary representation of 10 and 7 are 1010 and 0111 respectively. We can convert 10 to 7 in 3 steps:
- Flip the first bit from the right: 1010 -> 1011.
- Flip the third bit from the right: 1011 -> 1111.
- Flip the fourth bit from the right: 1111 -> 0111.
It can be shown we cannot convert 10 to 7 in less than 3 steps. Hence, we return 3.
```

**Example 2:**

```
Input: start = 3, goal = 4
Output: 3
Explanation: The binary representation of 3 and 4 are 011 and 100 respectively. We can convert 3 to 4 in 3 steps:
- Flip the first bit from the right: 011 -> 010.
- Flip the second bit from the right: 010 -> 000.
- Flip the third bit from the right: 000 -> 100.
It can be shown we cannot convert 3 to 4 in less than 3 steps. Hence, we return 3.
```

**Constraints:**

- `0 <= start, goal <= 109`

**Note:** This question is the same as [461: Hamming Distance.](https://leetcode.com/problems/hamming-distance/description/)

## Hints

- If the value of a bit in start and goal differ, then we need to flip that bit.
- Consider using the XOR operation to determine which bits need a bit flip.

## Similar Questions

- [或运算的最小翻转次数](https://leetcode.cn/problems/minimum-flips-to-make-a-or-b-equal-to-c/) (Medium)
- [使数组异或和等于 K 的最少操作次数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-xor-equal-to-k/) (Medium)
- [仅含置位位的最小整数](https://leetcode.cn/problems/smallest-number-with-all-set-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minBitFlips(int start, int goal) {
        
    }
};
```

---
id: "1680"
slug: "concatenation-of-consecutive-binary-numbers"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","math","simulation"]
ac_rate: 62.79397516075046
likes: 84
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/concatenation-of-consecutive-binary-numbers/"
leetcode_com_url: "https://leetcode.com/problems/concatenation-of-consecutive-binary-numbers/"
---

# 1680. 连接连续二进制数字 / Concatenation of Consecutive Binary Numbers

## 中文题目

给你一个整数 `n` ，请你将 `1` 到 `n` 的二进制表示连接起来，并返回连接结果对应的 **十进制** 数字对 `109 + 7` 取余的结果。

**示例 1：**

```
输入：n = 1
输出：1
解释：二进制的 "1" 对应着十进制的 1 。
```

**示例 2：**

```
输入：n = 3
输出：27
解释：二进制下，1，2 和 3 分别对应 "1" ，"10" 和 "11" 。
将它们依次连接，我们得到 "11011" ，对应着十进制的 27 。
```

**示例 3：**

```
输入：n = 12
输出：505379714
解释：连接结果为 "1101110010111011110001001101010111100" 。
对应的十进制数字为 118505380540 。
对 109 + 7 取余后，结果为 505379714 。
```

**提示：**

- `1 <= n <= 105`

## English Statement

Given an integer `n`, return *the **decimal value** of the binary string formed by concatenating the binary representations of* `1` *to* `n` *in order, **modulo*** `109 + 7`.

**Example 1:**

```
Input: n = 1
Output: 1
Explanation: "1" in binary corresponds to the decimal value 1. 
```

**Example 2:**

```
Input: n = 3
Output: 27
Explanation: In binary, 1, 2, and 3 corresponds to "1", "10", and "11".
After concatenating them, we have "11011", which corresponds to the decimal value 27.
```

**Example 3:**

```
Input: n = 12
Output: 505379714
Explanation: The concatenation results in "1101110010111011110001001101010111100".
The decimal value of that is 118505380540.
After modulo 109 + 7, the result is 505379714.
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- Express the nth number value in a recursion formula and think about how we can do a fast evaluation.

## Similar Questions

- [连接二进制表示可形成的最大数值](https://leetcode.cn/problems/maximum-possible-number-by-binary-concatenation/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def concatenatedBinary(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int concatenatedBinary(int n) {
        
    }
};
```

---
id: "面试题 05.07"
slug: "exchange-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation"]
ac_rate: 71.36050001547078
likes: 98
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/exchange-lcci/"
leetcode_com_url: "https://leetcode.com/problems/exchange-lcci/"
---

# 面试题 05.07. 配对交换 / Exchange LCCI

## 中文题目

配对交换。编写程序，交换某个整数的奇数位和偶数位，尽量使用较少的指令（也就是说，位 0 与位 1 交换，位 2 与位 3 交换，以此类推）。

**示例 1：**

```
 输入：num = 2（或者 0b10）
 输出：1 (或者 0b01)
```

**示例 2：**

```
 输入：num = 3
 输出：3
```

**提示:**

1. `num` 的范围在\[0, 2<sup>30</sup> - 1\]之间，不会发生整数溢出。

## English Statement

Write a program to swap odd and even bits in an integer with as few instructions as possible (e.g., bit 0 and bit 1 are swapped, bit 2 and bit 3 are swapped, and so on).

**Example1:**

```
 Input: num = 2（0b10）
 Output 1 (0b01)
```

**Example2:**

```
 Input: num = 3
 Output: 3
```

**Note:**

1. `0 <= num <=` 2^30 - 1
2. The result integer fits into 32-bit integer.

## Hints

- 交换每一对意味着把偶数位移到左边，奇数位移到右边。你能把这个问题分成几个部分吗？
- 你能创建一个代表偶数位的数字吗？那么你可以将偶数位移过一位吗？
- 二进制的1010等价于十进制的10，也相当于十六进制的0xA。那么二进制的101010...在十六进制中是什么？也就是说，你要如何表示1在奇数位上的1和0交替序列？如果反过来呢（1在偶数位）？
- 尝试用掩码0xaaaaaaaa和0x55555555提取偶数位和奇数位。然后尝试移动偶数位和奇数位来创建正确的数字。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def exchangeBits(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int exchangeBits(int num) {
        
    }
};
```

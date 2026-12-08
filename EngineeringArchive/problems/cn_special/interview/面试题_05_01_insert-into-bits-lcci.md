---
id: "面试题 05.01"
slug: "insert-into-bits-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation"]
ac_rate: 52.484248424842484
likes: 88
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/insert-into-bits-lcci/"
leetcode_com_url: "https://leetcode.com/problems/insert-into-bits-lcci/"
---

# 面试题 05.01. 插入 / Insert Into Bits LCCI

## 中文题目

给定两个整型数字 `N` 与 `M`，以及表示比特位置的 `i` 与 `j`（`i <= j`，且从 0 位开始计算）。

编写一种方法，使 `M` 对应的二进制数字插入 `N` 对应的二进制数字的第 `i ~ j` 位区域，不足之处用 `0` 补齐。具体插入过程如图所示。

![](https://pic.leetcode.cn/1610104070-NuLVQi-05.01.gif)

题目保证从 `i` 位到 `j` 位足以容纳 `M`， 例如： `M = 10011`，则 `i～j` 区域至少可容纳 5 位。

**示例 1：**

```
 输入：N = 1024(10000000000), M = 19(10011), i = 2, j = 6
 输出：N = 1100(10001001100)
```

**示例 2：**

```
 输入：N = 0, M = 31(11111), i = 0, j = 4
 输出：N = 31(11111)
```

## English Statement

You are given two 32-bit numbers, N and M, and two bit positions, i and j. Write a method to insert M into N such that M starts at bit j and ends at bit i. You can assume that the bits j through i have enough space to fit all of M. That is, if M = 10011, you can assume that there are at least 5 bits between j and i. You would not, for example, have j = 3 and i = 2, because M could not fully fit between bit 3 and bit 2.

**Example1:**

```
 Input: N = 10000000000, M = 10011, i = 2, j = 6
 Output: N = 10001001100
```

**Example2:**

```
 Input:  N = 0, M = 11111, i = 0, j = 4
 Output: N = 11111
```

## Hints

- 把这个分成几个部分。先将精力放在清除适当的位上。
- 要清除这些位，创建一个看起来像是一系列1，然后是0，然后是1的“位掩码”。
- 在开始或结束时很容易创建一个0的位掩码。但是，有一堆0时，你如何在中间创建一个零位掩码？简单的做法是，为左侧创建一个位掩码，然后为右侧创建一个位掩码。然后你可以合并两边。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def insertBits(self, N: int, M: int, i: int, j: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int insertBits(int N, int M, int i, int j) {
        
    }
};
```

---
id: "191"
slug: "number-of-1-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","divide-and-conquer"]
ac_rate: 79.77411530443149
likes: 719
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-1-bits/"
leetcode_com_url: "https://leetcode.com/problems/number-of-1-bits/"
---

# 191. 位1的个数 / Number of 1 Bits

## 中文题目

给定一个正整数 `n`，编写一个函数，获取一个正整数的二进制形式并返回其二进制表达式中 设置位 的个数（也被称为[汉明重量](https://baike.baidu.com/item/%E6%B1%89%E6%98%8E%E9%87%8D%E9%87%8F)）。

**示例 1：**

```
输入：n = 11
输出：3
解释：输入的二进制串 1011 中，共有 3 个设置位。
```

**示例 2：**

```
输入：n = 128
输出：1
解释：输入的二进制串 10000000 中，共有 1 个设置位。
```

**示例 3：**

```
输入：n = 2147483645
输出：30
解释：输入的二进制串 1111111111111111111111111111101 中，共有 30 个设置位。
```

**提示：**

- `1 <= n <= 231 - 1`

**进阶**：

- 如果多次调用这个函数，你将如何优化你的算法？

## English Statement

Given a positive integer `n`, write a function that returns the number of set bits in its binary representation (also known as the [Hamming weight](http://en.wikipedia.org/wiki/Hamming_weight)).

**Example 1:**

**Input:** n = 11

**Output:** 3

**Explanation:**

The input binary string **1011** has a total of three set bits.

**Example 2:**

**Input:** n = 128

**Output:** 1

**Explanation:**

The input binary string **10000000** has a total of one set bit.

**Example 3:**

**Input:** n = 2147483645

**Output:** 30

**Explanation:**

The input binary string **1111111111111111111111111111101** has a total of thirty set bits.

**Constraints:**

- `1 <= n <= 231 - 1`

**Follow up:** If this function is called many times, how would you optimize it?

## Hints

_No hints available._

## Similar Questions

- [颠倒二进制位](https://leetcode.cn/problems/reverse-bits/) (Easy)
- [2 的幂](https://leetcode.cn/problems/power-of-two/) (Easy)
- [比特位计数](https://leetcode.cn/problems/counting-bits/) (Easy)
- [二进制手表](https://leetcode.cn/problems/binary-watch/) (Easy)
- [汉明距离](https://leetcode.cn/problems/hamming-distance/) (Easy)
- [交替位二进制数](https://leetcode.cn/problems/binary-number-with-alternating-bits/) (Easy)
- [二进制表示中质数个计算置位](https://leetcode.cn/problems/prime-number-of-set-bits-in-binary-representation/) (Easy)
- [将日期转换为二进制表示](https://leetcode.cn/problems/convert-date-to-binary/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def hammingWeight(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int hammingWeight(int n) {
        
    }
};
```

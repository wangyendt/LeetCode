---
id: "190"
slug: "reverse-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","divide-and-conquer"]
ac_rate: 75.02256982828506
likes: 801
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-bits/"
leetcode_com_url: "https://leetcode.com/problems/reverse-bits/"
---

# 190. 颠倒二进制位 / Reverse Bits

## 中文题目

颠倒给定的 32 位有符号整数的二进制位。

**示例 1：**

**输入：**n = 43261596

**输出：**964176192

**解释：**

| 整数 | 二进制 |
| --- | --- |
| 43261596 | 00000010100101000001111010011100 |
| 964176192 | 00111001011110000010100101000000 |

**示例 2：**

**输入：**n = 2147483644

**输出：**1073741822

**解释：**

| 整数 | 二进制 |
| --- | --- |
| 2147483644 | 01111111111111111111111111111100 |
| 1073741822 | 00111111111111111111111111111110 |

**提示：**

- `0 <= n <= 231 - 2`
- `n` 为偶数

**进阶**: 如果多次调用这个函数，你将如何优化你的算法？

## English Statement

Reverse bits of a given 32 bits signed integer.

**Example 1:**

**Input:** n = 43261596

**Output:** 964176192

**Explanation:**

| Integer | Binary |
| --- | --- |
| 43261596 | 00000010100101000001111010011100 |
| 964176192 | 00111001011110000010100101000000 |

**Example 2:**

**Input:** n = 2147483644

**Output:** 1073741822

**Explanation:**

| Integer | Binary |
| --- | --- |
| 2147483644 | 01111111111111111111111111111100 |
| 1073741822 | 00111111111111111111111111111110 |

**Constraints:**

- `0 <= n <= 231 - 2`
- `n` is even.

**Follow up:** If this function is called many times, how would you optimize it?

## Hints

_No hints available._

## Similar Questions

- [整数反转](https://leetcode.cn/problems/reverse-integer/) (Medium)
- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)
- [反转两次的数字](https://leetcode.cn/problems/a-number-after-a-double-reversal/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def reverseBits(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reverseBits(int n) {
        
    }
};
```

---
id: "2595"
slug: "number-of-even-and-odd-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 80.2504816955684
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-even-and-odd-bits/"
leetcode_com_url: "https://leetcode.com/problems/number-of-even-and-odd-bits/"
---

# 2595. 奇偶位数 / Number of Even and Odd Bits

## 中文题目

给你一个 **正** 整数 `n` 。

用 `even` 表示在 `n` 的二进制形式（下标从 **0** 开始）中值为 `1` 的偶数下标的个数。

用 `odd` 表示在 `n` 的二进制形式（下标从 **0** 开始）中值为 `1` 的奇数下标的个数。

请注意，在数字的二进制表示中，位下标的顺序 **从右到左**。

返回整数数组 `answer` ，其中 `answer = [even, odd]` 。

**示例 1：**

**输入：**n = 50

**输出：**\[1,2\]

**解释：**

50 的二进制表示是 `110010`。

在下标 1，4，5 对应的值为 1。

**示例 2：**

**输入：**n = 2

**输出：**\[0,1\]

**解释：**

2 的二进制表示是 `10`。

只有下标 1 对应的值为 1。

**提示：**

- `1 <= n <= 1000`

## English Statement

You are given a **positive** integer `n`.

Let `even` denote the number of even indices in the binary representation of `n` with value 1.

Let `odd` denote the number of odd indices in the binary representation of `n` with value 1.

Note that bits are indexed from **right to left** in the binary representation of a number.

Return the array `[even, odd]`.

**Example 1:**

**Input:** n = 50

**Output:** \[1,2\]

**Explanation:**

The binary representation of 50 is `110010`.

It contains 1 on indices 1, 4, and 5.

**Example 2:**

**Input:** n = 2

**Output:** \[0,1\]

**Explanation:**

The binary representation of 2 is `10`.

It contains 1 only on index 1.

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Maintain two integer variables, even and odd, to count the number of even and odd indices in the binary representation of integer n.
- Divide n by 2 while n is positive, and if n modulo 2 is 1, add 1 to its corresponding variable.

## Similar Questions

- [统计位数为偶数的数字](https://leetcode.cn/problems/find-numbers-with-even-number-of-digits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def evenOddBit(self, n: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> evenOddBit(int n) {
        
    }
};
```

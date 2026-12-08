---
id: "3726"
slug: "remove-zeros-in-decimal-representation"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 76.17583212735167
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-zeros-in-decimal-representation/"
leetcode_com_url: "https://leetcode.com/problems/remove-zeros-in-decimal-representation/"
---

# 3726. 移除十进制表示中的所有零 / Remove Zeros in Decimal Representation

## 中文题目

给你一个**正整数**`n`。

返回一个整数，该整数是将 `n` 的十进制表示中所有的零都移除后得到的结果。

**示例 1：**

**输入：** n = 1020030

**输出：** 123

**解释：**

从 1**0**2**00**3**0** 中移除所有的零后，得到 123。

**示例 2：**

**输入：** n = 1

**输出：** 1

**解释：**

1 的十进制表示中没有零，因此结果为 1。

**提示：**

- `1 <= n <= 1015`

## English Statement

You are given a **positive** integer `n`.

Return the integer obtained by removing all zeros from the decimal representation of `n`.

**Example 1:**

**Input:** n = 1020030

**Output:** 123

**Explanation:**

After removing all zeros from 1**0**2**00**3**0**, we get 123.

**Example 2:**

**Input:** n = 1

**Output:** 1

**Explanation:**

1 has no zero in its decimal representation. Therefore, the answer is 1.

**Constraints:**

- `1 <= n <= 1015`

## Hints

- Convert to a string and filter out the `'0'` characters.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def removeZeros(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long removeZeros(long long n) {
        
    }
};
```

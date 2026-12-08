---
id: "405"
slug: "convert-a-number-to-hexadecimal"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","math","string"]
ac_rate: 55.12831160202641
likes: 332
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/convert-a-number-to-hexadecimal/"
leetcode_com_url: "https://leetcode.com/problems/convert-a-number-to-hexadecimal/"
---

# 405. 数字转换为十六进制数 / Convert a Number to Hexadecimal

## 中文题目

给定一个整数，编写一个算法将这个数转换为十六进制数。对于负整数，我们通常使用 [补码运算](https://baike.baidu.com/item/%E8%A1%A5%E7%A0%81/6854613?fr=aladdin) 方法。

答案字符串中的所有字母都应该是小写字符，并且除了 0 本身之外，答案中不应该有任何前置零。

**注意:** 不允许使用任何由库提供的将数字直接转换或格式化为十六进制的方法来解决这个问题。

**示例 1：**

```
输入：num = 26
输出："1a"
```

**示例 2：**

```
输入：num = -1
输出："ffffffff"
```

**提示：**

- `-231 <= num <= 231 - 1`

## English Statement

Given a 32-bit integer `num`, return *a string representing its hexadecimal representation*. For negative integers, [two’s complement](https://en.wikipedia.org/wiki/Two%27s_complement) method is used.

All the letters in the answer string should be lowercase characters, and there should not be any leading zeros in the answer except for the zero itself.

**Note:** You are not allowed to use any built-in library method to directly solve this problem.

**Example 1:**

```
Input: num = 26
Output: "1a"
```

**Example 2:**

```
Input: num = -1
Output: "ffffffff"
```

**Constraints:**

- `-231 <= num <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def toHex(self, num: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string toHex(int num) {
        
    }
};
```

---
id: "415"
slug: "add-strings"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","simulation"]
ac_rate: 55.23924344199628
likes: 928
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/add-strings/"
leetcode_com_url: "https://leetcode.com/problems/add-strings/"
---

# 415. 字符串相加 / Add Strings

## 中文题目

给定两个字符串形式的非负整数 `num1` 和`num2` ，计算它们的和并同样以字符串形式返回。

你不能使用任何內建的用于处理大整数的库（比如 `BigInteger`）， 也不能直接将输入的字符串转换为整数形式。

**示例 1：**

```
输入：num1 = "11", num2 = "123"
输出："134"
```

**示例 2：**

```
输入：num1 = "456", num2 = "77"
输出："533"
```

**示例 3：**

```
输入：num1 = "0", num2 = "0"
输出："0"
```

**提示：**

- `1 <= num1.length, num2.length <= 104`
- `num1` 和`num2` 都只包含数字 `0-9`
- `num1` 和`num2` 都不包含任何前导零

## English Statement

Given two non-negative integers, `num1` and `num2` represented as string, return *the sum of* `num1` *and* `num2` *as a string*.

You must solve the problem without using any built-in library for handling large integers (such as `BigInteger`). You must also not convert the inputs to integers directly.

**Example 1:**

```
Input: num1 = "11", num2 = "123"
Output: "134"
```

**Example 2:**

```
Input: num1 = "456", num2 = "77"
Output: "533"
```

**Example 3:**

```
Input: num1 = "0", num2 = "0"
Output: "0"
```

**Constraints:**

- `1 <= num1.length, num2.length <= 104`
- `num1` and `num2` consist of only digits.
- `num1` and `num2` don't have any leading zeros except for the zero itself.

## Hints

_No hints available._

## Similar Questions

- [两数相加](https://leetcode.cn/problems/add-two-numbers/) (Medium)
- [字符串相乘](https://leetcode.cn/problems/multiply-strings/) (Medium)
- [数组形式的整数加法](https://leetcode.cn/problems/add-to-array-form-of-integer/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string addStrings(string num1, string num2) {
        
    }
};
```

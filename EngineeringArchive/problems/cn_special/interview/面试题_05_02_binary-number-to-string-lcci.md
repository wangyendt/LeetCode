---
id: "面试题 05.02"
slug: "binary-number-to-string-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation","math","string"]
ac_rate: 76.85253660701079
likes: 149
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-number-to-string-lcci/"
leetcode_com_url: "https://leetcode.com/problems/binary-number-to-string-lcci/"
---

# 面试题 05.02. 二进制数转字符串 / Binary Number to String LCCI

## 中文题目

二进制数转字符串。给定一个介于 0 和 1 之间的实数（如 0.72），类型为 double，打印它的二进制表达式。如果该数字无法精确地用 32 位以内的二进制表示，则打印“ERROR”。

**示例 1：**

```
输入：0.625
输出："0.101"
```

**示例 2：**

```
输入：0.1
输出："ERROR"
提示：0.1 无法被二进制准确表示
```

**提示：**

- 32位包括输出中的 `"0."` 这两位。
- 题目保证输入用例的小数位数最多只有 `6` 位

## English Statement

Given a real number between 0 and 1 (e.g., 0.72) that is passed in as a double, print the binary representation. If the number cannot be represented accurately in binary with at most 32 characters, print "ERROR".

**Example1:**

```
 Input: 0.625
 Output: "0.101"
```

**Example2:**

```
 Input: 0.1
 Output: "ERROR"
 Note: 0.1 cannot be represented accurately in binary.
```

**Note:**

- This two charaters "0." should be counted into 32 characters.
- The number of decimal places for `num` is at most 6 digits

## Hints

- 为了解决这个问题，试着想想如何用它来处理整数。
- 像0.893这样的数字（以10为底），每个数字代表什么？那么以2为底的0.10 010中的每个数字代表什么？
- 一个数字如0.893（以10为底）表示8×101 + 9×102 + 3×103。将此系统转换为以2为底。
- 你将如何获得0.893中的第一个数字？如果乘以10，那么你会改变值得到8.93。如果乘以2，结果会是什么？
- 想想那些不能用二进制精确表示的值会发生什么。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def printBin(self, num: float) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string printBin(double num) {
        
    }
};
```

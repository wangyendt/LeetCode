---
id: "664"
slug: "strange-printer"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 65.10318949343339
likes: 371
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/strange-printer/"
leetcode_com_url: "https://leetcode.com/problems/strange-printer/"
---

# 664. 奇怪的打印机 / Strange Printer

## 中文题目

有台奇怪的打印机有以下两个特殊要求：

- 打印机每次只能打印由 **同一个字符** 组成的序列。
- 每次可以在从起始到结束的任意位置打印新字符，并且会覆盖掉原来已有的字符。

给你一个字符串 `s` ，你的任务是计算这个打印机打印它需要的最少打印次数。

**示例 1：**

```
输入：s = "aaabbb"
输出：2
解释：首先打印 "aaa" 然后打印 "bbb"。
```

**示例 2：**

```
输入：s = "aba"
输出：2
解释：首先打印 "aaa" 然后在第二个位置打印 "b" 覆盖掉原来的字符 'a'。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 由小写英文字母组成

## English Statement

There is a strange printer with the following two special properties:

- The printer can only print a sequence of **the same character** each time.
- At each turn, the printer can print new characters starting from and ending at any place and will cover the original existing characters.

Given a string `s`, return *the minimum number of turns the printer needed to print it*.

**Example 1:**

```
Input: s = "aaabbb"
Output: 2
Explanation: Print "aaa" first and then print "bbb".
```

**Example 2:**

```
Input: s = "aba"
Output: 2
Explanation: Print "aaa" first and then print "b" from the second place of the string, which will cover the existing character 'a'.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [移除盒子](https://leetcode.cn/problems/remove-boxes/) (Hard)
- [奇怪的打印机 II](https://leetcode.cn/problems/strange-printer-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def strangePrinter(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int strangePrinter(string s) {
        
    }
};
```

---
id: "91"
slug: "decode-ways"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 35.23842830379621
likes: 1683
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/decode-ways/"
leetcode_com_url: "https://leetcode.com/problems/decode-ways/"
---

# 91. 解码方法 / Decode Ways

## 中文题目

一条包含字母 `A-Z` 的消息通过以下映射进行了 **编码** ：

`"1" -> 'A'  "2" -> 'B'  ...  "25" -> 'Y'  "26" -> 'Z'`

然而，在 **解码** 已编码的消息时，你意识到有许多不同的方式来解码，因为有些编码被包含在其它编码当中（`"2"` 和 `"5"` 与 `"25"`）。

例如，`"11106"` 可以映射为：

- `"AAJF"` ，将消息分组为 `(1, 1, 10, 6)`
- `"KJF"` ，将消息分组为 `(11, 10, 6)`
- 消息不能分组为 `(1, 11, 06)` ，因为 `"06"` 不是一个合法编码（只有 "6" 是合法的）。

注意，可能存在无法解码的字符串。

给你一个只含数字的 **非空** 字符串 `s` ，请计算并返回 **解码** 方法的 **总数** 。如果没有合法的方式解码整个字符串，返回 `0`。

题目数据保证答案肯定是一个 **32 位** 的整数。

**示例 1：**

```
输入：s = "12"
输出：2
解释：它可以解码为 "AB"（1 2）或者 "L"（12）。
```

**示例 2：**

```
输入：s = "226"
输出：3
解释：它可以解码为 "BZ" (2 26), "VF" (22 6), 或者 "BBF" (2 2 6) 。
```

**示例 3：**

```
输入：s = "06"
输出：0
解释："06" 无法映射到 "F" ，因为存在前导零（"6" 和 "06" 并不等价）。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 只包含数字，并且可能包含前导零。

## English Statement

You have intercepted a secret message encoded as a string of numbers. The message is **decoded** via the following mapping:

`"1" -> 'A'  "2" -> 'B'  ...  "25" -> 'Y'  "26" -> 'Z'`

However, while decoding the message, you realize that there are many different ways you can decode the message because some codes are contained in other codes (`"2"` and `"5"` vs `"25"`).

For example, `"11106"` can be decoded into:

- `"AAJF"` with the grouping `(1, 1, 10, 6)`
- `"KJF"` with the grouping `(11, 10, 6)`
- The grouping `(1, 11, 06)` is invalid because `"06"` is not a valid code (only `"6"` is valid).

Note: there may be strings that are impossible to decode.  
   
 Given a string s containing only digits, return the **number of ways** to **decode** it. If the entire string cannot be decoded in any valid way, return `0`.

The test cases are generated so that the answer fits in a **32-bit** integer.

**Example 1:**

**Input:** s = "12"

**Output:** 2

**Explanation:**

"12" could be decoded as "AB" (1 2) or "L" (12).

**Example 2:**

**Input:** s = "226"

**Output:** 3

**Explanation:**

"226" could be decoded as "BZ" (2 26), "VF" (22 6), or "BBF" (2 2 6).

**Example 3:**

**Input:** s = "06"

**Output:** 0

**Explanation:**

"06" cannot be mapped to "F" because of the leading zero ("6" is different from "06"). In this case, the string is not a valid encoding, so return 0.

**Constraints:**

- `1 <= s.length <= 100`
- `s` contains only digits and may contain leading zero(s).

## Hints

_No hints available._

## Similar Questions

- [解码方法 II](https://leetcode.cn/problems/decode-ways-ii/) (Hard)
- [划分数字的方案数](https://leetcode.cn/problems/number-of-ways-to-separate-numbers/) (Hard)
- [统计打字方案数](https://leetcode.cn/problems/count-number-of-texts/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numDecodings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numDecodings(string s) {
        
    }
};
```

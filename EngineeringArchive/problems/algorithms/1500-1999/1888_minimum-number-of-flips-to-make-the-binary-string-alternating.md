---
id: "1888"
slug: "minimum-number-of-flips-to-make-the-binary-string-alternating"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","sliding-window"]
ac_rate: 49.81837381203801
likes: 179
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-flips-to-make-the-binary-string-alternating/"
---

# 1888. 使二进制字符串字符交替的最少反转次数 / Minimum Number of Flips to Make the Binary String Alternating

## 中文题目

给你一个二进制字符串 `s` 。你可以按任意顺序执行以下两种操作任意次：

- **类型 1 ：删除** 字符串 `s` 的第一个字符并将它 **添加** 到字符串结尾。
- **类型 2 ：选择** 字符串 `s` 中任意一个字符并将该字符 **反转** ，也就是如果值为 `'0'` ，则反转得到 `'1'` ，反之亦然。

请你返回使 `s` 变成 **交替** 字符串的前提下， **类型 2** 的 **最少** 操作次数 。

我们称一个字符串是 **交替** 的，需要满足任意相邻字符都不同。

- 比方说，字符串 `"010"` 和 `"1010"` 都是交替的，但是字符串 `"0100"` 不是。

**示例 1：**

```
输入：s = "111000"
输出：2
解释：执行第一种操作两次，得到 s = "100011" 。
然后对第三个和第六个字符执行第二种操作，得到 s = "101010" 。
```

**示例 2：**

```
输入：s = "010"
输出：0
解释：字符串已经是交替的。
```

**示例 3：**

```
输入：s = "1110"
输出：1
解释：对第二个字符执行第二种操作，得到 s = "1010" 。
```

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。

## English Statement

You are given a binary string `s`. You are allowed to perform two types of operations on the string in any sequence:

- **Type-1: Remove** the character at the start of the string `s` and **append** it to the end of the string.
- **Type-2: Pick** any character in `s` and **flip** its value, i.e., if its value is `'0'` it becomes `'1'` and vice-versa.

Return *the **minimum** number of **type-2** operations you need to perform* *such that* `s` *becomes **alternating**.*

The string is called **alternating** if no two adjacent characters are equal.

- For example, the strings `"010"` and `"1010"` are alternating, while the string `"0100"` is not.

**Example 1:**

```
Input: s = "111000"
Output: 2
Explanation: Use the first operation two times to make s = "100011".
Then, use the second operation on the third and sixth elements to make s = "101010".
```

**Example 2:**

```
Input: s = "010"
Output: 0
Explanation: The string is already alternating.
```

**Example 3:**

```
Input: s = "1110"
Output: 1
Explanation: Use the second operation on the second element to make s = "1010".
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Note what actually matters is how many 0s and 1s are in odd and even positions
- For every cyclic shift we need to count how many 0s and 1s are at each parity and convert the minimum between them for each parity

## Similar Questions

- [使数组变成交替数组的最少操作数](https://leetcode.cn/problems/minimum-operations-to-make-the-array-alternating/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minFlips(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlips(string s) {
        
    }
};
```

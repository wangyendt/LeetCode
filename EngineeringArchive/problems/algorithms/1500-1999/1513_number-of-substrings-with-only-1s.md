---
id: "1513"
slug: "number-of-substrings-with-only-1s"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 47.80265029572509
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-substrings-with-only-1s/"
leetcode_com_url: "https://leetcode.com/problems/number-of-substrings-with-only-1s/"
---

# 1513. 仅含 1 的子串数 / Number of Substrings With Only 1s

## 中文题目

给你一个二进制字符串 `s`（仅由 '0' 和 '1' 组成的字符串）。

返回所有字符都为 1 的子字符串的数目。

由于答案可能很大，请你将它对 10^9 + 7 取模后返回。

**示例 1：**

```
输入：s = "0110111"
输出：9
解释：共有 9 个子字符串仅由 '1' 组成
"1" -> 5 次
"11" -> 3 次
"111" -> 1 次
```

**示例 2：**

```
输入：s = "101"
输出：2
解释：子字符串 "1" 在 s 中共出现 2 次
```

**示例 3：**

```
输入：s = "111111"
输出：21
解释：每个子字符串都仅由 '1' 组成
```

**示例 4：**

```
输入：s = "000"
输出：0
```

**提示：**

- `s[i] == '0'` 或 `s[i] == '1'`
- `1 <= s.length <= 10^5`

## English Statement

Given a binary string `s`, return *the number of substrings with all characters* `1`*'s*. Since the answer may be too large, return it modulo `109 + 7`.

**Example 1:**

```
Input: s = "0110111"
Output: 9
Explanation: There are 9 substring in total with only 1's characters.
"1" -> 5 times.
"11" -> 3 times.
"111" -> 1 time.
```

**Example 2:**

```
Input: s = "101"
Output: 2
Explanation: Substring "1" is shown 2 times in s.
```

**Example 3:**

```
Input: s = "111111"
Output: 21
Explanation: Each substring contains only 1's characters.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Count number of 1s in each consecutive-1 group. For a group with n consecutive 1s, the total contribution of it to the final answer is (n + 1) \* n // 2.

## Similar Questions

- [统计同质子字符串的数目](https://leetcode.cn/problems/count-number-of-homogenous-substrings/) (Medium)
- [统计字符串中的元音子字符串](https://leetcode.cn/problems/count-vowel-substrings-of-a-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numSub(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSub(string s) {
        
    }
};
```

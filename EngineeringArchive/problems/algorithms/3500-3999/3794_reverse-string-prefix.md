---
id: "3794"
slug: "reverse-string-prefix"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 85.05886636727759
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-string-prefix/"
leetcode_com_url: "https://leetcode.com/problems/reverse-string-prefix/"
---

# 3794. 反转字符串前缀 / Reverse String Prefix

## 中文题目

给你一个字符串 `s` 和一个整数 `k`。

反转 `s` 的前 `k` 个字符，并返回结果字符串。

**示例 1:**

**输入:** s = "abcd", k = 2

**输出:** "bacd"

**解释:**

前 `k = 2` 个字符 `"ab"` 反转为 `"ba"`。最终得到的结果字符串为 `"bacd"`。

**示例 2:**

**输入:** s = "xyz", k = 3

**输出:** "zyx"

**解释:**

前 `k = 3` 个字符 `"xyz"` 反转为 `"zyx"`。最终得到的结果字符串为 `"zyx"`。

**示例 3:**

**输入:** s = "hey", k = 1

**输出:** "hey"

**解释:**

前 `k = 1` 个字符 `"h"` 在反转后保持不变。最终得到的结果字符串为 `"hey"`。

**提示:**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母组成。
- `1 <= k <= s.length`

## English Statement

You are given a string `s` and an integer `k`.

Reverse the first `k` characters of `s` and return the resulting string.

**Example 1:**

**Input:** s = "abcd", k = 2

**Output:** "bacd"

**Explanation:**​​​​​​​

The first `k = 2` characters `"ab"` are reversed to `"ba"`. The final resulting string is `"bacd"`.

**Example 2:**

**Input:** s = "xyz", k = 3

**Output:** "zyx"

**Explanation:**

The first `k = 3` characters `"xyz"` are reversed to `"zyx"`. The final resulting string is `"zyx"`.

**Example 3:**

**Input:** s = "hey", k = 1

**Output:** "hey"

**Explanation:**

The first `k = 1` character `"h"` remains unchanged on reversal. The final resulting string is `"hey"`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.
- `1 <= k <= s.length`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reversePrefix(string s, int k) {
        
    }
};
```

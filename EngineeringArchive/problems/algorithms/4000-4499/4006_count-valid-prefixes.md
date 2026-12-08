---
id: "4006"
slug: "count-valid-prefixes"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","counting"]
ac_rate: 87.30614589316485
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-prefixes/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-prefixes/"
---

# 4006. 统计有效前缀数目 / Count Valid Prefixes

## 中文题目

给你一个 **二进制** 字符串 `s`。

如果 `s` 的某个 **前缀** 的字符可以重新排列成一个 **交替** 字符串，那么该前缀被认为是 **有效** 的。

返回 `s` 中有效前缀的数量。

**二进制** 字符串是仅由 `'0'` 和 `'1'` 组成的字符串。

字符串的 **前缀** 是指从字符串的开头开始并延伸到其内任意点的 **子字符串**。

**子字符串** 是字符串中连续且 **非空** 的字符序列。

如果一个字符串中没有两个相邻字符相等，那么它被认为是 **交替** 的。

**示例 1：**

**输入：** s = "00101"

**输出：** 3

**解释：**

有效的前缀是：

- `"0"`：它已经是一个交替字符串。
- `"001"`：可以被重新排列成 `"010"`，这是一个交替字符串。
- `"00101"`：可以被重新排列成 `"01010"`，这是一个交替字符串。

因此，答案是 3。

**示例 2：**

**输入：** s = "101"

**输出：** 3

**解释：**

`s = "101"` 的所有前缀都已经是交替字符串。因此，答案是 3。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由 `'0'` 和 `'1'` 组成。

## English Statement

You are given a binary string `s`.

A prefix of `s` is considered **valid** if its characters can be rearranged to form an **alternating** string.

Return the number of valid prefixes of `s`.

A string is considered **alternating** if no two adjacent characters are equal.

**Example 1:**

**Input:** s = "00101"

**Output:** 3

**Explanation:**

The valid prefixes are:

- `"0"`: It is already an alternating string.
- `"001"`: It can be rearranged into `"010"`, which is an alternating string.
- `"00101"`: It can be rearranged into `"01010"`, which is an alternating string.

Thus, the answer is 3.

**Example 2:**

**Input:** s = "101"

**Output:** 3

**Explanation:**

All prefixes of `s = "101"` are already alternating strings. Thus, the answer is 3.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of `'0'` and `'1'`.

## Hints

- A binary string can be rearranged into an alternating string if the numbers of `'0'` and `'1'` differ by at most one.
- Scan `s` from left to right, maintain the counts of both characters in the current prefix, and count the prefixes satisfying this condition.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countValidPrefixes(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidPrefixes(string s) {
        
    }
};
```

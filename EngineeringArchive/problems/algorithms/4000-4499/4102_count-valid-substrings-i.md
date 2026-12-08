---
id: "4102"
slug: "count-valid-substrings-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","enumeration"]
ac_rate: 48.41008771929825
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-substrings-i/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-substrings-i/"
---

# 4102. 统计有效子字符串 I / Count Valid Substrings I

## 中文题目

给你一个仅由字符 `'a'`、`'b'` 和 `'c'` 组成的字符串 `s`。

如果一个字符串不包含 `"abc"` 作为 **子串** ，那么它被称为 **有效的** 。

返回 `s` 中 **有效子串** 的数量。起始或结束下标不同的子串分别计数。

**示例 1：**

**输入：** s = "abac"

**输出：** 10

**解释：**

以下子串不包含 `"abc"` 作为子串：

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[0..2] = "aba"`
- `s[0..3] = "abac"`
- `s[1..1] = "b"`
- `s[1..2] = "ba"`
- `s[1..3] = "bac"`
- `s[2..2] = "a"`
- `s[2..3] = "ac"`
- `s[3..3] = "c"`

因此，答案是 10。

**示例 2：**

**输入：** s = "abc"

**输出：** 5

**解释：**

以下子串不包含 `"abc"` 作为子串：

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[1..1] = "b"`
- `s[1..2] = "bc"`
- `s[2..2] = "c"`​​​​​​​

因此，答案是 5。

**示例 3：**

**输入：** s = "ac"

**输出：** 3

**解释：**

`s` 中的所有子串都不包含 `"abc"` 作为子串​​​​​​​。因此，答案是 3。

**提示：**

- `1 <= s.length <= 105`​​​​​​​
- `s` 仅由字符 `'a'`、`'b'` 和 `'c'` 组成。

## English Statement

You are given a string `s` consisting only of the characters `'a'`, `'b'`, and `'c'`.

A string is called **valid** if it does not contain `"abc"` as a **substring**.

Return the number of **valid substrings** in `s`. Substrings with different starting or ending indices are counted separately.

**Example 1:**

**Input:** s = "abac"

**Output:** 10

**Explanation:**

The following substrings don't contain `"abc"`​​​​​​​ as a substring:

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[0..2] = "aba"`
- `s[0..3] = "abac"`​​​​​​​
- `s[1..1] = "b"`
- `s[1..2] = "ba"`
- `s[1..3] = "bac"`
- `s[2..2] = "a"`
- `s[2..3] = "ac"`
- `s[3..3] = "c"`

Thus, the answer is 10.

**Example 2:**

**Input:** s = "abc"

**Output:** 5

**Explanation:**

The following substrings don't contain `"abc"`​​​​​​​ as a substring:

- `s[0..0] = "a"`
- `s[0..1] = "ab"`
- `s[1..1] = "b"`
- `s[1..2] = "bc"`
- `s[2..2] = "c"`​​​​​​​

Thus, the answer is 5.

**Example 3:**

**Input:** s = "ac"

**Output:** 3

**Explanation:**

All substrings in `s` don't contain `"abc"` as a substring​​​​​​​. Thus, the answer is 3.

**Constraints:**

- `1 <= s.length <= 105`​​​​​​​
- `s` only consists of `'a'`, `'b'`, and `'c'` characters.

## Hints

- Count valid substrings separately for each ending index `r`. A substring is invalid exactly when it contains a complete occurrence of `"abc"`.
- Among occurrences ending at or before `r`, let `p` be the largest starting index. A substring ending at `r` is valid exactly when its starting index is greater than `p`.
- Initialize `p = -1`. Whenever an occurrence of `"abc"` ends at `r`, update `p = r - 2`. Add `r - p` to the answer at every index, using a 64-bit total.

## Similar Questions

- [统计有效子字符串 II](https://leetcode.cn/problems/count-valid-substrings-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countValidSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countValidSubstrings(string s) {
        
    }
};
```

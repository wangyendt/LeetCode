---
id: "3517"
slug: "smallest-palindromic-rearrangement-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","counting-sort","sorting"]
ac_rate: 75.35868919263095
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-palindromic-rearrangement-i/"
leetcode_com_url: "https://leetcode.com/problems/smallest-palindromic-rearrangement-i/"
---

# 3517. 最小回文排列 I / Smallest Palindromic Rearrangement I

## 中文题目

给你一个 **回文** 字符串 `s`。

返回 `s` 的按字典序排列的 **最小** 回文排列。

如果一个字符串从前往后和从后往前读都相同，那么这个字符串是一个 **回文** 字符串。

**排列** 是字符串中所有字符的重排。

如果字符串 `a` 按字典序小于字符串 `b`，则表示在第一个不同的位置，`a` 中的字符比 `b` 中的对应字符在字母表中更靠前。  
 如果在前 `min(a.length, b.length)` 个字符中没有区别，则较短的字符串按字典序更小。

**示例 1：**

**输入：** s = "z"

**输出：** "z"

**解释：**

仅由一个字符组成的字符串已经是按字典序最小的回文。

**示例 2：**

**输入：** s = "babab"

**输出：** "abbba"

**解释：**

通过重排 `"babab"` → `"abbba"`，可以得到按字典序最小的回文。

**示例 3：**

**输入：** s = "daccad"

**输出：** "acddca"

**解释：**

通过重排 `"daccad"` → `"acddca"`，可以得到按字典序最小的回文。

**提示：**

- `1 <= s.length <= 105`
- `s` 由小写英文字母组成。
- 保证 `s` 是回文字符串。

## English Statement

You are given a **palindromic** string `s`.

Return the **lexicographically smallest** palindromic permutation of `s`.

**Example 1:**

**Input:** s = "z"

**Output:** "z"

**Explanation:**

A string of only one character is already the lexicographically smallest palindrome.

**Example 2:**

**Input:** s = "babab"

**Output:** "abbba"

**Explanation:**

Rearranging `"babab"` → `"abbba"` gives the smallest lexicographic palindrome.

**Example 3:**

**Input:** s = "daccad"

**Output:** "acddca"

**Explanation:**

Rearranging `"daccad"` → `"acddca"` gives the smallest lexicographic palindrome.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.
- `s` is guaranteed to be palindromic.

## Hints

- Consider a palindrome as composed of two mirror-image halves.
- Construct one half (using `s`), and then the other half is its reverse to obtain the lexicographically smallest permutation.

## Similar Questions

- [最短回文串](https://leetcode.cn/problems/shortest-palindrome/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestPalindrome(string s) {
        
    }
};
```

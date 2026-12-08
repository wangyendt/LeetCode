---
id: "1790"
slug: "check-if-one-string-swap-can-make-strings-equal"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 52.77093916652411
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-one-string-swap-can-make-strings-equal/"
leetcode_com_url: "https://leetcode.com/problems/check-if-one-string-swap-can-make-strings-equal/"
---

# 1790. 仅执行一次字符串交换能否使两个字符串相等 / Check if One String Swap Can Make Strings Equal

## 中文题目

给你长度相等的两个字符串 `s1` 和 `s2` 。一次 **字符串交换** 操作的步骤如下：选出某个字符串中的两个下标（不必不同），并交换这两个下标所对应的字符。

如果对 **其中一个字符串** 执行 **最多一次字符串交换** 就可以使两个字符串相等，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：s1 = "bank", s2 = "kanb"
输出：true
解释：例如，交换 s2 中的第一个和最后一个字符可以得到 "bank"
```

**示例 2：**

```
输入：s1 = "attack", s2 = "defend"
输出：false
解释：一次字符串交换无法使两个字符串相等
```

**示例 3：**

```
输入：s1 = "kelb", s2 = "kelb"
输出：true
解释：两个字符串已经相等，所以不需要进行字符串交换
```

**示例 4：**

```
输入：s1 = "abcd", s2 = "dcba"
输出：false
```

**提示：**

- `1 <= s1.length, s2.length <= 100`
- `s1.length == s2.length`
- `s1` 和 `s2` 仅由小写英文字母组成

## English Statement

You are given two strings `s1` and `s2` of equal length. A **string swap** is an operation where you choose two indices in a string (not necessarily different) and swap the characters at these indices.

Return `true` *if it is possible to make both strings equal by performing **at most one string swap** on **exactly one** of the strings.* Otherwise, return `false`.

**Example 1:**

```
Input: s1 = "bank", s2 = "kanb"
Output: true
Explanation: For example, swap the first character with the last character of s2 to make "bank".
```

**Example 2:**

```
Input: s1 = "attack", s2 = "defend"
Output: false
Explanation: It is impossible to make them equal with one string swap.
```

**Example 3:**

```
Input: s1 = "kelb", s2 = "kelb"
Output: true
Explanation: The two strings are already equal, so no string swap operation is required.
```

**Constraints:**

- `1 <= s1.length, s2.length <= 100`
- `s1.length == s2.length`
- `s1` and `s2` consist of only lowercase English letters.

## Hints

- The answer is false if the number of nonequal positions in the strings is not equal to 0 or 2.
- Check that these positions have the same set of characters.

## Similar Questions

- [亲密字符串](https://leetcode.cn/problems/buddy-strings/) (Easy)
- [使字符串中不同字符的数目相等](https://leetcode.cn/problems/make-number-of-distinct-characters-equal/) (Medium)
- [统计近似相等数对 I](https://leetcode.cn/problems/count-almost-equal-pairs-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool areAlmostEqual(string s1, string s2) {
        
    }
};
```

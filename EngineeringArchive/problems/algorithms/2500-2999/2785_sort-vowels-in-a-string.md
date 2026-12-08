---
id: "2785"
slug: "sort-vowels-in-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","sorting"]
ac_rate: 81.25071366041183
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-vowels-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/sort-vowels-in-a-string/"
---

# 2785. 将字符串中的元音字母排序 / Sort Vowels in a String

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，将 `s` 中的元素重新 **排列** 得到新的字符串 `t` ，它满足：

- 所有辅音字母都在原来的位置上。更正式的，如果满足 `0 <= i < s.length` 的下标 `i` 处的 `s[i]` 是个辅音字母，那么 `t[i] = s[i]` 。
- 元音字母都必须以他们的 **ASCII** 值按 **非递减** 顺序排列。更正式的，对于满足 `0 <= i < j < s.length` 的下标 `i` 和 `j` ，如果 `s[i]` 和 `s[j]` 都是元音字母，那么 `t[i]` 的 ASCII 值不能大于 `t[j]` 的 ASCII 值。

请你返回结果字母串。

元音字母为 `'a'` ，`'e'` ，`'i'` ，`'o'` 和 `'u'` ，它们可能是小写字母也可能是大写字母，辅音字母是除了这 5 个字母以外的所有字母。

**示例 1：**

```
输入：s = "lEetcOde"
输出："lEOtcede"
解释：'E' ，'O' 和 'e' 是 s 中的元音字母，'l' ，'t' ，'c' 和 'd' 是所有的辅音。将元音字母按照 ASCII 值排序，辅音字母留在原地。
```

**示例 2：**

```
输入：s = "lYmpH"
输出："lYmpH"
解释：s 中没有元音字母（s 中都为辅音字母），所以我们返回 "lYmpH" 。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含英语字母表中的 **大写** 和 **小写** 字母。

## English Statement

Given a **0-indexed** string `s`, **permute** `s` to get a new string `t` such that:

- All consonants remain in their original places. More formally, if there is an index `i` with `0 <= i < s.length` such that `s[i]` is a consonant, then `t[i] = s[i]`.
- The vowels must be sorted in the **nondecreasing** order of their **ASCII** values. More formally, for pairs of indices `i`, `j` with `0 <= i < j < s.length` such that `s[i]` and `s[j]` are vowels, then `t[i]` must not have a higher ASCII value than `t[j]`.

Return *the resulting string*.

The vowels are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`, and they can appear in lowercase or uppercase. Consonants comprise all letters that are not vowels.

**Example 1:**

```
Input: s = "lEetcOde"
Output: "lEOtcede"
Explanation: 'E', 'O', and 'e' are the vowels in s; 'l', 't', 'c', and 'd' are all consonants. The vowels are sorted according to their ASCII values, and the consonants remain in the same places.
```

**Example 2:**

```
Input: s = "lYmpH"
Output: "lYmpH"
Explanation: There are no vowels in s (all characters in s are consonants), so we return "lYmpH".
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of letters of the English alphabet in **uppercase and lowercase**.

## Hints

- Add all the vowels in an array and sort the array.
- Replace characters in string s if it's a vowel from the new array.

## Similar Questions

- [反转字符串中的元音字母](https://leetcode.cn/problems/reverse-vowels-of-a-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def sortVowels(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string sortVowels(string s) {
        
    }
};
```

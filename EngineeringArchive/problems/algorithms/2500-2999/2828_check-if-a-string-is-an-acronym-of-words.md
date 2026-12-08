---
id: "2828"
slug: "check-if-a-string-is-an-acronym-of-words"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 84.46218774951522
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-a-string-is-an-acronym-of-words/"
leetcode_com_url: "https://leetcode.com/problems/check-if-a-string-is-an-acronym-of-words/"
---

# 2828. 判别首字母缩略词 / Check if a String Is an Acronym of Words

## 中文题目

给你一个字符串数组 `words` 和一个字符串 `s` ，请你判断 `s` 是不是 `words` 的 **首字母缩略词** 。

如果可以按顺序串联 `words` 中每个字符串的第一个字符形成字符串 `s` ，则认为 `s` 是 `words` 的首字母缩略词。例如，`"ab"` 可以由 `["apple", "banana"]` 形成，但是无法从 `["bear", "aardvark"]` 形成。

如果 `s` 是 `words` 的首字母缩略词，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：words = ["alice","bob","charlie"], s = "abc"
输出：true
解释：words 中 "alice"、"bob" 和 "charlie" 的第一个字符分别是 'a'、'b' 和 'c'。因此，s = "abc" 是首字母缩略词。 
```

**示例 2：**

```
输入：words = ["an","apple"], s = "a"
输出：false
解释：words 中 "an" 和 "apple" 的第一个字符分别是 'a' 和 'a'。
串联这些字符形成的首字母缩略词是 "aa" 。
因此，s = "a" 不是首字母缩略词。
```

**示例 3：**

```
输入：words = ["never","gonna","give","up","on","you"], s = "ngguoy"
输出：true
解释：串联数组 words 中每个字符串的第一个字符，得到字符串 "ngguoy" 。
因此，s = "ngguoy" 是首字母缩略词。 
```

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 10`
- `1 <= s.length <= 100`
- `words[i]` 和 `s` 由小写英文字母组成

## English Statement

Given an array of strings `words` and a string `s`, determine if `s` is an **acronym** of words.

The string `s` is considered an acronym of `words` if it can be formed by concatenating the **first** character of each string in `words` **in order**. For example, `"ab"` can be formed from `["apple", "banana"]`, but it can't be formed from `["bear", "aardvark"]`.

Return `true` *if* `s` *is an acronym of* `words`*, and* `false` *otherwise.*

**Example 1:**

```
Input: words = ["alice","bob","charlie"], s = "abc"
Output: true
Explanation: The first character in the words "alice", "bob", and "charlie" are 'a', 'b', and 'c', respectively. Hence, s = "abc" is the acronym. 
```

**Example 2:**

```
Input: words = ["an","apple"], s = "a"
Output: false
Explanation: The first character in the words "an" and "apple" are 'a' and 'a', respectively. 
The acronym formed by concatenating these characters is "aa". 
Hence, s = "a" is not the acronym.
```

**Example 3:**

```
Input: words = ["never","gonna","give","up","on","you"], s = "ngguoy"
Output: true
Explanation: By concatenating the first character of the words in the array, we get the string "ngguoy". 
Hence, s = "ngguoy" is the acronym.
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 10`
- `1 <= s.length <= 100`
- `words[i]` and `s` consist of lowercase English letters.

## Hints

- Concatenate the first characters of the strings in `words`, and compare the resulting concatenation to `s`.

## Similar Questions

- [单词缩写](https://leetcode.cn/problems/word-abbreviation/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isAcronym(self, words: List[str], s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isAcronym(vector<string>& words, string s) {
        
    }
};
```

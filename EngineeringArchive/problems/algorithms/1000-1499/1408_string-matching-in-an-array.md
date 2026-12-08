---
id: "1408"
slug: "string-matching-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string","string-matching"]
ac_rate: 64.54824161645814
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/string-matching-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/string-matching-in-an-array/"
---

# 1408. 数组中的字符串匹配 / String Matching in an Array

## 中文题目

给你一个字符串数组 `words` ，数组中的每个字符串都可以看作是一个单词。请你按 **任意** 顺序返回 `words` 中是其他单词的 子字符串 的所有单词。

**示例 1：**

```
输入：words = ["mass","as","hero","superhero"]
输出：["as","hero"]
解释："as" 是 "mass" 的子字符串，"hero" 是 "superhero" 的子字符串。
["hero","as"] 也是有效的答案。
```

**示例 2：**

```
输入：words = ["leetcode","et","code"]
输出：["et","code"]
解释："et" 和 "code" 都是 "leetcode" 的子字符串。
```

**示例 3：**

```
输入：words = ["blue","green","bu"]
输出：[]
```

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 30`
- `words[i]` 仅包含小写英文字母。
- 题目数据 **保证** `words` 的每个字符串都是独一无二的。

## English Statement

Given an array of string `words`, return all strings in `words` that are a substring of another word. You can return the answer in **any order**.

**Example 1:**

```
Input: words = ["mass","as","hero","superhero"]
Output: ["as","hero"]
Explanation: "as" is substring of "mass" and "hero" is substring of "superhero".
["hero","as"] is also a valid answer.
```

**Example 2:**

```
Input: words = ["leetcode","et","code"]
Output: ["et","code"]
Explanation: "et", "code" are substring of "leetcode".
```

**Example 3:**

```
Input: words = ["blue","green","bu"]
Output: []
Explanation: No string of words is substring of another string.
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 30`
- `words[i]` contains only lowercase English letters.
- All the strings of `words` are **unique**.

## Hints

- Bruteforce to find if one string is substring of another or use KMP algorithm.

## Similar Questions

- [子字符串异或查询](https://leetcode.cn/problems/substring-xor-queries/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> stringMatching(vector<string>& words) {
        
    }
};
```

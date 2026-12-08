---
id: "1160"
slug: "find-words-that-can-be-formed-by-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 68.50302922447212
likes: 202
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/"
leetcode_com_url: "https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/"
---

# 1160. 拼写单词 / Find Words That Can Be Formed by Characters

## 中文题目

给定一个字符串数组 `words` 和一个字符串 `chars`。

如果字符串可以由 `chars` 中的字符组成（每个字符在 **每个** `words` 中只能使用一次），则认为它是好的。

返回 `words` 中所有好的字符串的长度之和。

**示例 1：**

```
输入：words = ["cat","bt","hat","tree"], chars = "atach"
输出：6
解释： 
可以形成字符串 "cat" 和 "hat"，所以答案是 3 + 3 = 6。
```

**示例 2：**

```
输入：words = ["hello","world","leetcode"], chars = "welldonehoneyr"
输出：10
解释：
可以形成字符串 "hello" 和 "world"，所以答案是 5 + 5 = 10。
```

**提示：**

- `1 <= words.length <= 1000`
- `1 <= words[i].length, chars.length <= 100`
- `words[i]` 和 `chars` 中都仅包含小写英文字母

## English Statement

You are given an array of strings `words` and a string `chars`.

A string is **good** if it can be formed by characters from `chars` (each character can only be used once for **each** word in `words`).

Return *the sum of lengths of all good strings in words*.

**Example 1:**

```
Input: words = ["cat","bt","hat","tree"], chars = "atach"
Output: 6
Explanation: The strings that can be formed are "cat" and "hat" so the answer is 3 + 3 = 6.
```

**Example 2:**

```
Input: words = ["hello","world","leetcode"], chars = "welldonehoneyr"
Output: 10
Explanation: The strings that can be formed are "hello" and "world" so the answer is 5 + 5 = 10.
```

**Constraints:**

- `1 <= words.length <= 1000`
- `1 <= words[i].length, chars.length <= 100`
- `words[i]` and `chars` consist of lowercase English letters.

## Hints

- Solve the problem for each string in `words` independently.
- Now try to think in frequency of letters.
- Count how many times each character occurs in string `chars`.
- To form a string using characters from `chars`, the frequency of each character in `chars` must be greater than or equal the frequency of that character in the string to be formed.

## Similar Questions

- [赎金信](https://leetcode.cn/problems/ransom-note/) (Easy)
- [重排字符形成目标字符串](https://leetcode.cn/problems/rearrange-characters-to-make-target-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCharacters(vector<string>& words, string chars) {
        
    }
};
```

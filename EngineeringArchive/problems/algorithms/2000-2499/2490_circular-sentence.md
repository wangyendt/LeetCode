---
id: "2490"
slug: "circular-sentence"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 72.88448505526863
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/circular-sentence/"
leetcode_com_url: "https://leetcode.com/problems/circular-sentence/"
---

# 2490. 回环句 / Circular Sentence

## 中文题目

**句子** 是由单个空格分隔的一组单词，且不含前导或尾随空格。

- 例如，`"Hello World"`、`"HELLO"`、`"hello world hello world"` 都是符合要求的句子。

单词 **仅** 由大写和小写英文字母组成。且大写和小写字母会视作不同字符。

如果句子满足下述全部条件，则认为它是一个 **回环句** ：

- 句子中每个单词的最后一个字符等于下一个单词的第一个字符。
- 最后一个单词的最后一个字符和第一个单词的第一个字符相等。

例如，`"leetcode exercises sound delightful"`、`"eetcode"`、`"leetcode eats soul"` 都是回环句。然而，`"Leetcode is cool"`、`"happy Leetcode"`、`"Leetcode"` 和 `"I like Leetcode"` 都 **不** 是回环句。

给你一个字符串 `sentence` ，请你判断它是不是一个回环句。如果是，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：sentence = "leetcode exercises sound delightful"
输出：true
解释：句子中的单词是 ["leetcode", "exercises", "sound", "delightful"] 。
- leetcode 的最后一个字符和 exercises 的第一个字符相等。
- exercises 的最后一个字符和 sound 的第一个字符相等。
- sound 的最后一个字符和 delightful 的第一个字符相等。
- delightful 的最后一个字符和 leetcode 的第一个字符相等。
这个句子是回环句。
```

**示例 2：**

```
输入：sentence = "eetcode"
输出：true
解释：句子中的单词是 ["eetcode"] 。
- eetcode 的最后一个字符和 eetcode 的第一个字符相等。
这个句子是回环句。
```

**示例 3：**

```
输入：sentence = "Leetcode is cool"
输出：false
解释：句子中的单词是 ["Leetcode", "is", "cool"] 。
- Leetcode 的最后一个字符和 is 的第一个字符 不 相等。 
这个句子 不 是回环句。
```

**提示：**

- `1 <= sentence.length <= 500`
- `sentence` 仅由大小写英文字母和空格组成
- `sentence` 中的单词由单个空格进行分隔
- 不含任何前导或尾随空格

## English Statement

A **sentence** is a list of words that are separated by a **single** space with no leading or trailing spaces.

- For example, `"Hello World"`, `"HELLO"`, `"hello world hello world"` are all sentences.

Words consist of **only** uppercase and lowercase English letters. Uppercase and lowercase English letters are considered different.

A sentence is **circular** if:

- The last character of each word in the sentence is equal to the first character of its next word.
- The last character of the last word is equal to the first character of the first word.

For example, `"leetcode exercises sound delightful"`, `"eetcode"`, ` "leetcode eats soul"  `are all circular sentences. However, `"Leetcode is cool"`, `"happy Leetcode"`, `"Leetcode"` and `"I like Leetcode"` are **not** circular sentences.

Given a string `sentence`, return `true` *if it is circular*. Otherwise, return `false`.

**Example 1:**

```
Input: sentence = "leetcode exercises sound delightful"
Output: true
Explanation: The words in sentence are ["leetcode", "exercises", "sound", "delightful"].
- leetcode's last character is equal to exercises's first character.
- exercises's last character is equal to sound's first character.
- sound's last character is equal to delightful's first character.
- delightful's last character is equal to leetcode's first character.
The sentence is circular.
```

**Example 2:**

```
Input: sentence = "eetcode"
Output: true
Explanation: The words in sentence are ["eetcode"].
- eetcode's last character is equal to eetcode's first character.
The sentence is circular.
```

**Example 3:**

```
Input: sentence = "Leetcode is cool"
Output: false
Explanation: The words in sentence are ["Leetcode", "is", "cool"].
- Leetcode's last character is not equal to is's first character.
The sentence is not circular.
```

**Constraints:**

- `1 <= sentence.length <= 500`
- `sentence` consist of only lowercase and uppercase English letters and spaces.
- The words in `sentence` are separated by a single space.
- There are no leading or trailing spaces.

## Hints

- Check the character before the empty space and the character after the empty space.
- Check the first character and the last character of the sentence.

## Similar Questions

- [拆炸弹](https://leetcode.cn/problems/defuse-the-bomb/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isCircularSentence(string sentence) {
        
    }
};
```

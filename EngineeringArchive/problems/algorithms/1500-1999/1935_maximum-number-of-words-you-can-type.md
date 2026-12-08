---
id: "1935"
slug: "maximum-number-of-words-you-can-type"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 77.97585686570382
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-words-you-can-type/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-words-you-can-type/"
---

# 1935. 可以输入的最大单词数 / Maximum Number of Words You Can Type

## 中文题目

键盘出现了一些故障，有些字母键无法正常工作。而键盘上所有其他键都能够正常工作。

给你一个由若干单词组成的字符串 `text` ，单词间由单个空格组成（不含前导和尾随空格）；另有一个字符串 `brokenLetters` ，由所有已损坏的不同字母键组成，返回你可以使用此键盘完全输入的 `text` 中单词的数目。

**示例 1：**

```
输入：text = "hello world", brokenLetters = "ad"
输出：1
解释：无法输入 "world" ，因为字母键 'd' 已损坏。
```

**示例 2：**

```
输入：text = "leet code", brokenLetters = "lt"
输出：1
解释：无法输入 "leet" ，因为字母键 'l' 和 't' 已损坏。
```

**示例 3：**

```
输入：text = "leet code", brokenLetters = "e"
输出：0
解释：无法输入任何单词，因为字母键 'e' 已损坏。
```

**提示：**

- `1 <= text.length <= 104`
- `0 <= brokenLetters.length <= 26`
- `text` 由若干用单个空格分隔的单词组成，且不含任何前导和尾随空格
- 每个单词仅由小写英文字母组成
- `brokenLetters` 由 **互不相同** 的小写英文字母组成

## English Statement

There is a malfunctioning keyboard where some letter keys do not work. All other keys on the keyboard work properly.

Given a string `text` of words separated by a single space (no leading or trailing spaces) and a string `brokenLetters` of all **distinct** letter keys that are broken, return *the **number of words** in* `text` *you can fully type using this keyboard*.

**Example 1:**

```
Input: text = "hello world", brokenLetters = "ad"
Output: 1
Explanation: We cannot type "world" because the 'd' key is broken.
```

**Example 2:**

```
Input: text = "leet code", brokenLetters = "lt"
Output: 1
Explanation: We cannot type "leet" because the 'l' and 't' keys are broken.
```

**Example 3:**

```
Input: text = "leet code", brokenLetters = "e"
Output: 0
Explanation: We cannot type either word because the 'e' key is broken.
```

**Constraints:**

- `1 <= text.length <= 104`
- `0 <= brokenLetters.length <= 26`
- `text` consists of words separated by a single space without any leading or trailing spaces.
- Each word only consists of lowercase English letters.
- `brokenLetters` consists of **distinct** lowercase English letters.

## Hints

- Check each word separately if it can be typed.
- A word can be typed if all its letters are not broken.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int canBeTypedWords(string text, string brokenLetters) {
        
    }
};
```

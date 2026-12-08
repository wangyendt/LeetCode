---
id: "2000"
slug: "reverse-prefix-of-word"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","two-pointers","string"]
ac_rate: 77.11088813889143
likes: 90
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-prefix-of-word/"
leetcode_com_url: "https://leetcode.com/problems/reverse-prefix-of-word/"
---

# 2000. 反转单词前缀 / Reverse Prefix of Word

## 中文题目

给你一个下标从 **0** 开始的字符串 `word` 和一个字符 `ch` 。找出 `ch` 第一次出现的下标 `i` ，**反转** `word` 中从下标 `0` 开始、直到下标 `i` 结束（含下标 `i` ）的那段字符。如果 `word` 中不存在字符 `ch` ，则无需进行任何操作。

- 例如，如果 `word = "abcdefd"` 且 `ch = 'd'` ，那么你应该 **反转** 从下标 0 开始、直到下标 `3` 结束（含下标 `3` ）。结果字符串将会是 `"dcbaefd"` 。

返回 **结果字符串** 。

**示例 1：**

```
输入：word = "abcdefd", ch = 'd'
输出："dcbaefd"
解释："d" 第一次出现在下标 3 。 
反转从下标 0 到下标 3（含下标 3）的这段字符，结果字符串是 "dcbaefd" 。
```

**示例 2：**

```
输入：word = "xyxzxe", ch = 'z'
输出："zxyxxe"
解释："z" 第一次也是唯一一次出现是在下标 3 。
反转从下标 0 到下标 3（含下标 3）的这段字符，结果字符串是 "zxyxxe" 。
```

**示例 3：**

```
输入：word = "abcd", ch = 'z'
输出："abcd"
解释："z" 不存在于 word 中。
无需执行反转操作，结果字符串是 "abcd" 。
```

**提示：**

- `1 <= word.length <= 250`
- `word` 由小写英文字母组成
- `ch` 是一个小写英文字母

## English Statement

Given a **0-indexed** string `word` and a character `ch`, **reverse** the segment of `word` that starts at index `0` and ends at the index of the **first occurrence** of `ch` (**inclusive**). If the character `ch` does not exist in `word`, do nothing.

- For example, if `word = "abcdefd"` and `ch = "d"`, then you should **reverse** the segment that starts at `0` and ends at `3` (**inclusive**). The resulting string will be `"dcbaefd"`.

Return *the resulting string*.

**Example 1:**

```
Input: word = "abcdefd", ch = "d"
Output: "dcbaefd"
Explanation: The first occurrence of "d" is at index 3. 
Reverse the part of word from 0 to 3 (inclusive), the resulting string is "dcbaefd".
```

**Example 2:**

```
Input: word = "xyxzxe", ch = "z"
Output: "zxyxxe"
Explanation: The first and only occurrence of "z" is at index 3.
Reverse the part of word from 0 to 3 (inclusive), the resulting string is "zxyxxe".
```

**Example 3:**

```
Input: word = "abcd", ch = "z"
Output: "abcd"
Explanation: "z" does not exist in word.
You should not do any reverse operation, the resulting string is "abcd".
```

**Constraints:**

- `1 <= word.length <= 250`
- `word` consists of lowercase English letters.
- `ch` is a lowercase English letter.

## Hints

- Find the first index where ch appears.
- Find a way to reverse a substring of word.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reversePrefix(string word, char ch) {
        
    }
};
```

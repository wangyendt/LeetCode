---
id: "1156"
slug: "swap-for-longest-repeated-character-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 51.68633909781316
likes: 233
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/swap-for-longest-repeated-character-substring/"
leetcode_com_url: "https://leetcode.com/problems/swap-for-longest-repeated-character-substring/"
---

# 1156. 单字符重复子串的最大长度 / Swap For Longest Repeated Character Substring

## 中文题目

如果字符串中的所有字符都相同，那么这个字符串是单字符重复的字符串。

给你一个字符串 `text`，你只能交换其中两个字符一次或者什么都不做，然后得到一些单字符重复的子串。返回其中最长的子串的长度。

**示例 1：**

```
输入：text = "ababa"
输出：3
```

**示例 2：**

```
输入：text = "aaabaaa"
输出：6
```

**示例 3：**

```
输入：text = "aaabbaaa"
输出：4
```

**示例 4：**

```
输入：text = "aaaaa"
输出：5
```

**示例 5：**

```
输入：text = "abcdef"
输出：1
```

**提示：**

- `1 <= text.length <= 20000`
- `text` 仅由小写英文字母组成。

## English Statement

You are given a string `text`. You can swap two of the characters in the `text`.

Return *the length of the longest substring with repeated characters*.

**Example 1:**

```
Input: text = "ababa"
Output: 3
Explanation: We can swap the first 'b' with the last 'a', or the last 'b' with the first 'a'. Then, the longest repeated character substring is "aaa" with length 3.
```

**Example 2:**

```
Input: text = "aaabaaa"
Output: 6
Explanation: Swap 'b' with the last 'a' (or the first 'a'), and we get longest repeated character substring "aaaaaa" with length 6.
```

**Example 3:**

```
Input: text = "aaaaa"
Output: 5
Explanation: No need to swap, longest repeated character substring is "aaaaa" with length is 5.
```

**Constraints:**

- `1 <= text.length <= 2 * 104`
- `text` consist of lowercase English characters only.

## Hints

- There are two cases: a block of characters, or two blocks of characters between one different character. By keeping a run-length encoded version of the string, we can easily check these cases.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxRepOpt1(self, text: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxRepOpt1(string text) {
        
    }
};
```

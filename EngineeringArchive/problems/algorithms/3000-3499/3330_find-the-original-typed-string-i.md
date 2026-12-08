---
id: "3330"
slug: "find-the-original-typed-string-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 74.49868479486216
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-original-typed-string-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-original-typed-string-i/"
---

# 3330. 找到初始输入字符串 I / Find the Original Typed String I

## 中文题目

Alice 正在她的电脑上输入一个字符串。但是她打字技术比较笨拙，她 **可能** 在一个按键上按太久，导致一个字符被输入 **多次** 。

尽管 Alice 尽可能集中注意力，她仍然可能会犯错 **至多** 一次。

给你一个字符串 `word` ，它表示 **最终** 显示在 Alice 显示屏上的结果。

请你返回 Alice 一开始可能想要输入字符串的总方案数。

**示例 1：**

**输入：**word = "abbcccc"

**输出：**5

**解释：**

可能的字符串包括：`"abbcccc"` ，`"abbccc"` ，`"abbcc"` ，`"abbc"` 和 `"abcccc"` 。

**示例 2：**

**输入：**word = "abcd"

**输出：**1

**解释：**

唯一可能的字符串是 `"abcd"` 。

**示例 3：**

**输入：**word = "aaaa"

**输出：**4

**提示：**

- `1 <= word.length <= 100`
- `word` 只包含小写英文字母。

## English Statement

Alice is attempting to type a specific string on her computer. However, she tends to be clumsy and **may** press a key for too long, resulting in a character being typed **multiple** times.

Although Alice tried to focus on her typing, she is aware that she may still have done this **at most** *once*.

You are given a string `word`, which represents the **final** output displayed on Alice's screen.

Return the total number of *possible* original strings that Alice *might* have intended to type.

**Example 1:**

**Input:** word = "abbcccc"

**Output:** 5

**Explanation:**

The possible strings are: `"abbcccc"`, `"abbccc"`, `"abbcc"`, `"abbc"`, and `"abcccc"`.

**Example 2:**

**Input:** word = "abcd"

**Output:** 1

**Explanation:**

The only possible string is `"abcd"`.

**Example 3:**

**Input:** word = "aaaa"

**Output:** 4

**Constraints:**

- `1 <= word.length <= 100`
- `word` consists only of lowercase English letters.

## Hints

- Any group of consecutive characters might have been the mistake.

## Similar Questions

- [键盘行](https://leetcode.cn/problems/keyboard-row/) (Easy)
- [故障键盘](https://leetcode.cn/problems/faulty-keyboard/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def possibleStringCount(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int possibleStringCount(string word) {
        
    }
};
```

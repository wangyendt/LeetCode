---
id: "3333"
slug: "find-the-original-typed-string-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 43.64486821984348
likes: 40
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-original-typed-string-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-original-typed-string-ii/"
---

# 3333. 找到初始输入字符串 II / Find the Original Typed String II

## 中文题目

Alice 正在她的电脑上输入一个字符串。但是她打字技术比较笨拙，她 **可能** 在一个按键上按太久，导致一个字符被输入 **多次** 。

给你一个字符串 `word` ，它表示 **最终** 显示在 Alice 显示屏上的结果。同时给你一个 **正** 整数 `k` ，表示一开始 Alice 输入字符串的长度 **至少** 为 `k` 。

请你返回 Alice 一开始可能想要输入字符串的总方案数。

由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**word = "aabbccdd", k = 7

**输出：**5

**解释：**

可能的字符串包括：`"aabbccdd"` ，`"aabbccd"` ，`"aabbcdd"` ，`"aabccdd"` 和 `"abbccdd"` 。

**示例 2：**

**输入：**word = "aabbccdd", k = 8

**输出：**1

**解释：**

唯一可能的字符串是 `"aabbccdd"` 。

**示例 3：**

**输入：**word = "aaabbb", k = 3

**输出：**8

**提示：**

- `1 <= word.length <= 5 * 105`
- `word` 只包含小写英文字母。
- `1 <= k <= 2000`

## English Statement

Alice is attempting to type a specific string on her computer. However, she tends to be clumsy and **may** press a key for too long, resulting in a character being typed **multiple** times.

You are given a string `word`, which represents the **final** output displayed on Alice's screen. You are also given a **positive** integer `k`.

Return the total number of *possible* original strings that Alice *might* have intended to type, if she was trying to type a string of size **at least** `k`.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** word = "aabbccdd", k = 7

**Output:** 5

**Explanation:**

The possible strings are: `"aabbccdd"`, `"aabbccd"`, `"aabbcdd"`, `"aabccdd"`, and `"abbccdd"`.

**Example 2:**

**Input:** word = "aabbccdd", k = 8

**Output:** 1

**Explanation:**

The only possible string is `"aabbccdd"`.

**Example 3:**

**Input:** word = "aaabbb", k = 3

**Output:** 8

**Constraints:**

- `1 <= word.length <= 5 * 105`
- `word` consists only of lowercase English letters.
- `1 <= k <= 2000`

## Hints

- Instead of solving for at least `k`, can we solve for at most `k - 1` length?

## Similar Questions

- [键盘行](https://leetcode.cn/problems/keyboard-row/) (Easy)
- [故障键盘](https://leetcode.cn/problems/faulty-keyboard/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def possibleStringCount(self, word: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int possibleStringCount(string word, int k) {
        
    }
};
```

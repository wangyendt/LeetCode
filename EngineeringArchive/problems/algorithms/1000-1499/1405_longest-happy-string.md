---
id: "1405"
slug: "longest-happy-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","heap-priority-queue"]
ac_rate: 63.47579630985228
likes: 246
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-happy-string/"
leetcode_com_url: "https://leetcode.com/problems/longest-happy-string/"
---

# 1405. 最长快乐字符串 / Longest Happy String

## 中文题目

如果字符串中不含有任何 `'aaa'`，`'bbb'` 或 `'ccc'` 这样的字符串作为子串，那么该字符串就是一个「快乐字符串」。

给你三个整数 `a`，`b` ，`c`，请你返回 **任意一个** 满足下列全部条件的字符串 `s`：

- `s` 是一个尽可能长的快乐字符串。
- `s` 中 **最多** 有`a` 个字母 `'a'`、`b` 个字母 `'b'`、`c` 个字母 `'c'` 。
- ` s  `中只含有 `'a'`、`'b'` 、`'c'` 三种字母。

如果不存在这样的字符串 `s` ，请返回一个空字符串 `""`。

**示例 1：**

```
输入：a = 1, b = 1, c = 7
输出："ccaccbcc"
解释："ccbccacc" 也是一种正确答案。
```

**示例 2：**

```
输入：a = 2, b = 2, c = 1
输出："aabbc"
```

**示例 3：**

```
输入：a = 7, b = 1, c = 0
输出："aabaa"
解释：这是该测试用例的唯一正确答案。
```

**提示：**

- `0 <= a, b, c <= 100`
- `a + b + c > 0`

## English Statement

A string `s` is called **happy** if it satisfies the following conditions:

- `s` only contains the letters `'a'`, `'b'`, and `'c'`.
- `s` does not contain any of `"aaa"`, `"bbb"`, or `"ccc"` as a substring.
- `s` contains **at most** `a` occurrences of the letter `'a'`.
- `s` contains **at most** `b` occurrences of the letter `'b'`.
- `s` contains **at most** `c` occurrences of the letter `'c'`.

Given three integers `a`, `b`, and `c`, return *the **longest possible happy** string*. If there are multiple longest happy strings, return *any of them*. If there is no such string, return *the empty string* `""`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: a = 1, b = 1, c = 7
Output: "ccaccbcc"
Explanation: "ccbccacc" would also be a correct answer.
```

**Example 2:**

```
Input: a = 7, b = 1, c = 0
Output: "aabaa"
Explanation: It is the only correct answer in this case.
```

**Constraints:**

- `0 <= a, b, c <= 100`
- `a + b + c > 0`

## Hints

- Use a greedy approach.
- Use the letter with the maximum current limit that can be added without breaking the condition.

## Similar Questions

- [重构字符串](https://leetcode.cn/problems/reorganize-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string longestDiverseString(int a, int b, int c) {
        
    }
};
```

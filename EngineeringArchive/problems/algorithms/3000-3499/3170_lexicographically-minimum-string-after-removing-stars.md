---
id: "3170"
slug: "lexicographically-minimum-string-after-removing-stars"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","hash-table","string","heap-priority-queue"]
ac_rate: 51.14529836840431
likes: 58
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-minimum-string-after-removing-stars/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/"
---

# 3170. 删除星号以后字典序最小的字符串 / Lexicographically Minimum String After Removing Stars

## 中文题目

给你一个字符串 `s` 。它可能包含任意数量的 `'*'` 字符。你的任务是删除所有的 `'*'` 字符。

当字符串还存在至少一个 `'*'` 字符时，你可以执行以下操作：

- 删除最左边的 `'*'` 字符，同时删除该星号字符左边一个字典序 **最小** 的字符。如果有多个字典序最小的字符，你可以删除它们中的任意一个。

请你返回删除所有 `'*'` 字符以后，剩余字符连接而成的 字典序最小 的字符串。

**示例 1：**

**输入：**s = "aaba\*"

**输出：**"aab"

**解释：**

删除 `'*'` 号和它左边的其中一个 `'a'` 字符。如果我们选择删除 `s[3]` ，`s` 字典序最小。

**示例 2：**

**输入：**s = "abc"

**输出：**"abc"

**解释：**

字符串中没有 `'*'` 字符。

**提示：**

- `1 <= s.length <= 105`
- `s` 只含有小写英文字母和 `'*'` 字符。
- 输入保证操作可以删除所有的 `'*'` 字符。

## English Statement

You are given a string `s`. It may contain any number of `'*'` characters. Your task is to remove all `'*'` characters.

While there is a `'*'`, do the following operation:

- Delete the leftmost `'*'` and the **smallest** non-`'*'` character to its *left*. If there are several smallest characters, you can delete any of them.

Return the lexicographically smallest resulting string after removing all `'*'` characters.

**Example 1:**

**Input:** s = "aaba\*"

**Output:** "aab"

**Explanation:**

We should delete one of the `'a'` characters with `'*'`. If we choose `s[3]`, `s` becomes the lexicographically smallest.

**Example 2:**

**Input:** s = "abc"

**Output:** "abc"

**Explanation:**

There is no `'*'` in the string.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of lowercase English letters and `'*'`.
- The input is generated such that it is possible to delete all `'*'` characters.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def clearStars(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string clearStars(string s) {
        
    }
};
```

---
id: "3926"
slug: "count-valid-word-occurrences"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 47.37304902176302
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-word-occurrences/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-word-occurrences/"
---

# 3926. 有效单词计数 / Count Valid Word Occurrences

## 中文题目

给你一个字符串数组 `chunks`。按顺序将这些字符串拼接起来，形成一个字符串 `s`。

另给定一个字符串数组 `queries`。

**单词** 定义为 `s` 的一个 **子串**，并满足：

- 由小写英文字母（`'a'` 到 `'z'`）组成；
- 可以包含连字符（`'-'`），但仅当每个连字符两侧都被小写英文字母包围时才允许；
- 它不是某个同样满足上述条件更长子串的一部分。

任何不是小写英文字母或合法连字符的字符都会作为分隔符。

返回一个整数数组 `ans`，其中 `ans[i]` 表示 `queries[i]` 作为单词在 `s` 中出现的次数。

**子串** 是字符串中一个连续的 **非空** 字符序列。

**示例 1：**

**输入：** chunks = \["hello wor","ld hello"\], queries = \["hello","world","wor"\]

**输出：** \[2,1,0\]

**解释：**

- 将 `chunks` 中的所有字符串拼接后，得到 `s = "hello world hello"`。
- `s` 中的有效单词为 `"hello"`（出现两次）和 `"world"`（出现一次）。
- 因此，`ans = [2, 1, 0]`。

**示例 2：**

**输入：** chunks = \["a--b a-","-c"\], queries = \["a","b","c"\]

**输出：** \[2,1,1\]

**解释：**

- 将 `chunks` 中的所有字符串拼接后，得到 `s = "a--b a--c"`。
- `s` 中的有效单词为 `"a"`（出现两次）、`"b"`（出现一次）和 `"c"`（出现一次）。
- 因此，`ans = [2, 1, 1]`。

**示例 3：**

**输入：** chunks = \["hello"\], queries = \["hello","ell"\]

**输出：** \[1,0\]

**解释：**

- `s` 中唯一的有效单词是 `"hello"`，出现一次。
- 因此，`ans = [1, 0]`。

**提示：**

- `1 <= chunks.length <= 105`
- `1 <= chunks[i].length <= 105`
- `chunks[i]` 可以由小写英文字母、空格和连字符组成。
- 所有 `chunks` 中字符串的总长度不超过 `105`
- `1 <= queries.length <= 105`
- `1 <= queries[i].length <= 105`
- `queries[i]` 是一个有效单词
- 所有 `queries` 中字符串的总长度不超过 `105`

## English Statement

You are given an array of strings `chunks`. Concatenate all strings in `chunks` in order to form a string `s`.

You are also given an array of strings `queries`.

A **joiner hyphen** is a hyphen character `'-'` in `s` whose previous and next characters both exist and are lowercase English letters.

A **word** is a **maximal** substring of `s` consisting only of lowercase English letters and **joiner hyphens**.

All other characters, including spaces and hyphens that are not **joiner hyphens**, are treated as separators.

Return an integer array `ans`, where `ans[i]` is the number of times `queries[i]` appears as a word in `s`.

**Example 1:**

**Input:** chunks = \["hello wor","ld hello"\], queries = \["hello","world","wor"\]

**Output:** \[2,1,0\]

**Explanation:**

- After concatenating all strings in `chunks`, `s = "hello world hello"`.
- The words are `"hello"`, `"world"`, and `"hello"`.
- The substring `"wor"` appears inside `"world"`, but it is not a full word.

**Example 2:**

**Input:** chunks = \["a-b a--b ","a-","b"\], queries = \["a-b","a","b"\]

**Output:** \[2,1,1\]

**Explanation:**

- After concatenating all strings in `chunks`, `s = "a-b a--b a-b"`.
- In `"a-b"`, the hyphen is a joiner hyphen because it is between two lowercase English letters, so `"a-b"` is one word.
- In `"a--b"`, neither hyphen is a joiner hyphen, so it is split into the words `"a"` and `"b"`.
- Therefore, the words are `"a-b"`, `"a"`, `"b"`, and `"a-b"`.

**Example 3:**

**Input:** chunks = \["-cat dog- mouse"\], queries = \["cat","dog","mouse","cat-dog"\]

**Output:** \[1,1,1,0\]

**Explanation:**

- After concatenating all strings in `chunks`, `s = "-cat dog- mouse"`.
- The leading hyphen before `"cat"` and the trailing hyphen after `"dog"` are not joiner hyphens, so they are separators.
- The words are `"cat"`, `"dog"`, and `"mouse"`.

**Constraints:**

- `1 <= chunks.length <= 105`
- `1 <= chunks[i].length <= 105`
- The total length of all strings in `chunks` does not exceed `105`.
- `chunks[i]` consists only of lowercase English letters, spaces, and `'-'`.
- `1 <= queries.length <= 105`
- `1 <= queries[i].length <= 105`
- The total length of all strings in `queries` does not exceed `105`.
- `queries[i]` consists only of lowercase English letters and `'-'`.
- `queries[i]` is a valid word: it does not start or end with `'-'`, and it does not contain two consecutive hyphens.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countWordOccurrences(self, chunks: list[str], queries: list[str]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countWordOccurrences(vector<string>& chunks, vector<string>& queries) {
        
    }
};
```

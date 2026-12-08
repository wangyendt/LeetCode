---
id: "3545"
slug: "minimum-deletions-for-at-most-k-distinct-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","hash-table","string","counting","sorting"]
ac_rate: 75.90481737249355
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletions-for-at-most-k-distinct-characters/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/"
---

# 3545. 不同字符数量最多为 K 时的最少删除数 / Minimum Deletions for At Most K Distinct Characters

## 中文题目

给你一个字符串 `s`（由小写英文字母组成）和一个整数 `k`。

你的任务是删除字符串中的一些字符（可以不删除任何字符），使得结果字符串中的 **不同字符数量** 最多为 `k`。

返回为达到上述目标所需删除的 **最小** 字符数量。

**示例 1：**

**输入：** s = "abc", k = 2

**输出：** 1

**解释：**

- `s` 有三个不同的字符：`'a'`、`'b'` 和 `'c'`，每个字符的出现频率为 1。
- 由于最多只能有 `k = 2` 个不同字符，需要删除某一个字符的所有出现。
- 例如，删除所有 `'c'` 后，结果字符串中的不同字符数最多为 `k`。因此，答案是 1。

**示例 2：**

**输入：** s = "aabb", k = 2

**输出：** 0

**解释：**

- `s` 有两个不同的字符（`'a'` 和 `'b'`），它们的出现频率分别为 2 和 2。
- 由于最多可以有 `k = 2` 个不同字符，不需要删除任何字符。因此，答案是 0。

**示例 3：**

**输入：** s = "yyyzz", k = 1

**输出：** 2

**解释：**

- `s` 有两个不同的字符（`'y'` 和 `'z'`），它们的出现频率分别为 3 和 2。
- 由于最多只能有 `k = 1` 个不同字符，需要删除某一个字符的所有出现。
- 删除所有 `'z'` 后，结果字符串中的不同字符数最多为 `k`。因此，答案是 2。

**提示：**

- `1 <= s.length <= 16`
- `1 <= k <= 16`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters, and an integer `k`.

Your task is to delete some (possibly none) of the characters in the string so that the number of **distinct** characters in the resulting string is **at most** `k`.

Return the **minimum** number of deletions required to achieve this.

**Example 1:**

**Input:** s = "abc", k = 2

**Output:** 1

**Explanation:**

- `s` has three distinct characters: `'a'`, `'b'` and `'c'`, each with a frequency of 1.
- Since we can have at most `k = 2` distinct characters, remove all occurrences of any one character from the string.
- For example, removing all occurrences of `'c'` results in at most `k` distinct characters. Thus, the answer is 1.

**Example 2:**

**Input:** s = "aabb", k = 2

**Output:** 0

**Explanation:**

- `s` has two distinct characters (`'a'` and `'b'`) with frequencies of 2 and 2, respectively.
- Since we can have at most `k = 2` distinct characters, no deletions are required. Thus, the answer is 0.

**Example 3:**

**Input:** s = "yyyzz", k = 1

**Output:** 2

**Explanation:**

- `s` has two distinct characters (`'y'` and `'z'`) with frequencies of 3 and 2, respectively.
- Since we can have at most `k = 1` distinct character, remove all occurrences of any one character from the string.
- Removing all `'z'` results in at most `k` distinct characters. Thus, the answer is 2.

**Constraints:**

- `1 <= s.length <= 16`
- `1 <= k <= 16`
- `s` consists only of lowercase English letters.

## Hints

- Compute the frequency of each character in `s` and collect these into a list `counts`.
- Sort `counts` in ascending order.
- Let `d` = (number of distinct characters) – `k`. If `d <= 0`, return 0.
- Otherwise, the minimum deletions is the sum of the first `d` entries in `counts` (removing the `d` least-frequent characters).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDeletion(string s, int k) {
        
    }
};
```

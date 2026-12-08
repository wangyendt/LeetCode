---
id: "3981"
slug: "count-distinct-ways-to-form-target-from-two-strings"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 66.34255796559461
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-distinct-ways-to-form-target-from-two-strings/"
leetcode_com_url: "https://leetcode.com/problems/count-distinct-ways-to-form-target-from-two-strings/"
---

# 3981. 统计从两个字符串形成目标字符串的不同方案数 / Count Distinct Ways to Form Target from Two Strings

## 中文题目

给你三个字符串 `word1`、`word2` 和 `target`。

你的任务是计算从 `word1` 和 `word2` 中选择字符以形成 `target` 的方案数，需满足以下条件：

- 对于 `target` 中的每个字符，从 `word1` 或 `word2` 中选择一个匹配的字符。
- 从 `word1` 中选择的下标必须是 **严格** 递增的。
- 从 `word2` 中选择的下标必须是 **严格** 递增的。
- 必须从 `word1` 和 `word2` **两者** 中 **至少** 各选择一个字符。

如果对于 `target` 中的 **至少** 一个位置，选择的字符来自不同的字符串或不同的下标，则认为两种方案是不同的。

返回方案数。由于答案可能非常大，请返回它**对** `109 + 7` **取余** 后的结果。

**示例 1：**

**输入：** word1 = "abc", word2 = "bac", target = "abc"

**输出：** 5

**解释：**

有 5 种形成 `target` 的方案：

- `word1[0] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`
- `word1[0] = 'a'`, `word2[0] = 'b'`, `word1[2] = 'c'`
- `word1[0] = 'a'`, `word2[0] = 'b'`, `word2[2] = 'c'`
- `word2[1] = 'a'`, `word1[1] = 'b'`, `word1[2] = 'c'`
- `word2[1] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`

所有方案都保持了每个字符串内部递增的下标顺序，并且从每个字符串中至少选择了一个字符。

**示例 2：**

**输入：** word1 = "cd", word2 = "cd", target = "ccd"

**输出：** 4

**解释：**

有 4 种形成 `target` 的方案：

- `word1[0] = 'c'`, `word2[0] = 'c'`, `word1[1] = 'd'`
- `word1[0] = 'c'`, `word2[0] = 'c'`, `word2[1] = 'd'`
- `word2[0] = 'c'`, `word1[0] = 'c'`, `word1[1] = 'd'`
- `word2[0] = 'c'`, `word1[0] = 'c'`, `word2[1] = 'd'`

`target` 中的前两个 `'c'` 字符必须分别来自两个字符串。最后一个 `'d'` 可以从任意一个字符串中选择。

**示例 3：**

**输入：** word1 = "xy", word2 = "xy", target = "xyxy"

**输出：** 2

**解释：**

有 2 种形成 `target` 的方案：

- `word1[0] = 'x'`, `word1[1] = 'y'`, `word2[0] = 'x'`, `word2[1] = 'y'`
- `word2[0] = 'x'`, `word2[1] = 'y'`, `word1[0] = 'x'`, `word1[1] = 'y'`

`target` 中的每个 `"xy"` 部分完全来自同一个字符串。

**示例 4：**

**输入：** word1 = "ab", word2 = "cde", target = "ace"

**输出：** 1

**解释：**

唯一的方案是选择 `word1[0] = 'a'`、`word2[0] = 'c'` 和 `word2[2] = 'e'`。因此，答案为 1 。

**提示：**

- `1 <= word1.length, word2.length, target.length <= 100`
- `word1`、`word2` 和 `target` 仅由小写英文字母组成。

## English Statement

You are given three strings `word1`, `word2`, and `target`.

Your task is to count the number of ways to form `target` by choosing characters from `word1` and `word2` under the following conditions:

- For each character of `target`, choose one matching character from either `word1` or `word2`.
- The chosen indices from `word1` must be **strictly** increasing.
- The chosen indices from `word2` must be **strictly** increasing.
- **At least** one character must be chosen from **both** `word1` and `word2`.

Two ways are considered different if, for **at least** one position in `target`, the chosen character comes from a different string or a different index.

Return the number of ways. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** word1 = "abc", word2 = "bac", target = "abc"

**Output:** 5

**Explanation:**

There are 5 ways to form `target`:

- `word1[0] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`
- `word1[0] = 'a'`, `word2[0] = 'b'`, `word1[2] = 'c'`
- `word1[0] = 'a'`, `word2[0] = 'b'`, `word2[2] = 'c'`
- `word2[1] = 'a'`, `word1[1] = 'b'`, `word1[2] = 'c'`
- `word2[1] = 'a'`, `word1[1] = 'b'`, `word2[2] = 'c'`

All ways preserve the increasing index order inside each string and choose at least one character from each string.

**Example 2:**

**Input:** word1 = "cd", word2 = "cd", target = "ccd"

**Output:** 4

**Explanation:**

There are 4 ways to form `target`:

- `word1[0] = 'c'`, `word2[0] = 'c'`, `word1[1] = 'd'`
- `word1[0] = 'c'`, `word2[0] = 'c'`, `word2[1] = 'd'`
- `word2[0] = 'c'`, `word1[0] = 'c'`, `word1[1] = 'd'`
- `word2[0] = 'c'`, `word1[0] = 'c'`, `word2[1] = 'd'`

The first two `'c'` characters in `target` must come one from each string. The final `'d'` can be chosen from either string.

**Example 3:**

**Input:** word1 = "xy", word2 = "xy", target = "xyxy"

**Output:** 2

**Explanation:**

There are 2 ways to form `target`:

- `word1[0] = 'x'`, `word1[1] = 'y'`, `word2[0] = 'x'`, `word2[1] = 'y'`
- `word2[0] = 'x'`, `word2[1] = 'y'`, `word1[0] = 'x'`, `word1[1] = 'y'`

Each `"xy"` part in `target` comes entirely from one string.

**Example 4:**

**Input:** word1 = "ab", word2 = "cde", target = "ace"

**Output:** 1

**Explanation:**

The only way is to choose `word1[0] = 'a'`, `word2[0] = 'c'`, and `word2[2] = 'e'`. Thus, the answer is 1.

**Constraints:**

- `1 <= word1.length, word2.length, target.length <= 100`
- `word1`, `word2`, and `target` consist of lowercase English letters only.

## Hints

- Use dynamic programming over the current position in `target` and the next available indices in `word1` and `word2`.
- For each character of `target`, try choosing a matching character from `word1` or from `word2`, then move only the corresponding string's index forward.
- Track whether at least one character has been chosen from each string. This can be represented using a bitmask.
- The final answer is the number of ways where all characters of `target` have been formed and both strings have been used.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def interleaveCharacters(self, word1: str, word2: str, target: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int interleaveCharacters(string word1, string word2, string target) {
        
    }
};
```

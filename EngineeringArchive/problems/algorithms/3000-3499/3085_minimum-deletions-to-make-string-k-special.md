---
id: "3085"
slug: "minimum-deletions-to-make-string-k-special"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","counting","sorting"]
ac_rate: 57.639858976917445
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletions-to-make-string-k-special/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletions-to-make-string-k-special/"
---

# 3085. 成为 K 特殊字符串需要删除的最少字符数 / Minimum Deletions to Make String K-Special

## 中文题目

给你一个字符串 `word` 和一个整数 `k`。

如果 `|freq(word[i]) - freq(word[j])| <= k` 对于字符串中所有下标 `i` 和 `j` 都成立，则认为 `word` 是 **k 特殊字符串**。

此处，`freq(x)` 表示字符 `x` 在 `word` 中的出现频率，而 `|y|` 表示 `y` 的绝对值。

返回使 `word` 成为 **k 特殊字符串** 需要删除的字符的最小数量。

**示例 1：**

**输入：**word = "aabcaba", k = 0

**输出：**3

**解释：**可以删除 `2` 个 `"a"` 和 `1` 个 `"c"` 使 `word` 成为 `0` 特殊字符串。`word` 变为 `"baba"`，此时 `freq('a') == freq('b') == 2`。

**示例 2：**

**输入：**word = "dabdcbdcdcd", k = 2

**输出：**2

**解释：**可以删除 `1` 个 `"a"` 和 `1` 个 `"d"` 使 `word` 成为 `2` 特殊字符串。`word` 变为 `"bdcbdcdcd"`，此时 `freq('b') == 2`，`freq('c') == 3`，`freq('d') == 4`。

**示例 3：**

**输入：**word = "aaabaaa", k = 2

**输出：**1

**解释：**可以删除 1 个 `"b"` 使 `word` 成为 `2`特殊字符串。因此，`word` 变为 `"aaaaaa"`，此时每个字母的频率都是 `6`。

**提示：**

- `1 <= word.length <= 105`
- `0 <= k <= 105`
- `word` 仅由小写英文字母组成。

## English Statement

You are given a string `word` and an integer `k`.

We consider `word` to be **k-special** if `|freq(word[i]) - freq(word[j])| <= k` for all indices `i` and `j` in the string.

Here, `freq(x)` denotes the frequency of the character `x` in `word`, and `|y|` denotes the absolute value of `y`.

Return *the **minimum** number of characters you need to delete to make* `word` ***k-special***.

**Example 1:**

**Input:** word = "aabcaba", k = 0

**Output:** 3

**Explanation:** We can make `word` `0`-special by deleting `2` occurrences of `"a"` and `1` occurrence of `"c"`. Therefore, `word` becomes equal to `"baba"` where `freq('a') == freq('b') == 2`.

**Example 2:**

**Input:** word = "dabdcbdcdcd", k = 2

**Output:** 2

**Explanation:** We can make `word` `2`-special by deleting `1` occurrence of `"a"` and `1` occurrence of `"d"`. Therefore, `word` becomes equal to "bdcbdcdcd" where `freq('b') == 2`, `freq('c') == 3`, and `freq('d') == 4`.

**Example 3:**

**Input:** word = "aaabaaa", k = 2

**Output:** 1

**Explanation:** We can make `word` `2`-special by deleting `1` occurrence of `"b"`. Therefore, `word` becomes equal to `"aaaaaa"` where each letter's frequency is now uniformly `6`.

**Constraints:**

- `1 <= word.length <= 105`
- `0 <= k <= 105`
- `word` consists only of lowercase English letters.

## Hints

- Count the frequency of each letter.
- Suppose we select several characters as the final answer, and let `x` be the character with the smallest frequency in the answer. It can be shown that out of the selected characters, the optimal solution will never delete an occurrence of character `x` to obtain the answer.
- We will fix a character `c` and assume that it will be the character with the smallest frequency in the answer. Suppose its frequency is `x`.
- Then, for every other character, we will count the number of occurrences that will be deleted. Suppose that the current character has `y` occurrences.

  1. If y < x, we need to delete all of them.
  2. if y > x + k, we should delete y - x - k of such character.
  3. Otherwise we don’t need to delete it.

## Similar Questions

- [字符频次唯一的最小删除次数](https://leetcode.cn/problems/minimum-deletions-to-make-character-frequencies-unique/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumDeletions(self, word: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDeletions(string word, int k) {
        
    }
};
```

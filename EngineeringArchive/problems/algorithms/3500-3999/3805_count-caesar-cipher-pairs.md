---
id: "3805"
slug: "count-caesar-cipher-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","string","counting"]
ac_rate: 67.55490787967108
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-caesar-cipher-pairs/"
leetcode_com_url: "https://leetcode.com/problems/count-caesar-cipher-pairs/"
---

# 3805. 统计凯撒加密对数目 / Count Caesar Cipher Pairs

## 中文题目

给你一个由 `n` 个字符串组成的数组 `words`。每个字符串的长度均为 `m` 且仅包含小写英文字母。

如果我们可以通过执行以下操作任意次数（可能为零次）使得两个字符串 `s` 和 `t` 变得 **相等**，则称这两个字符串是 **相似** 的。

- 选择 `s` 或 `t` 。
- 将所选字符串中的 **每个** 字母替换为字母表中的下一个字母（循环替换）。`'z'` 之后的下一个字母是 `'a'`。

计算满足以下条件的下标对 `(i, j)` 的数量：

- `i < j`
- `words[i]` 和 `words[j]` 是 **相似** 的。

返回一个整数，表示此类下标对的数量。

**示例 1：**

**输入：** words = \["fusion","layout"\]

**输出：** 1

**解释：**

`words[0] = "fusion"` 和 `words[1] = "layout"` 是相似的，因为我们可以对 `"fusion"` 执行 6 次操作。字符串 `"fusion"` 的变化如下。

- `"fusion"`
- `"gvtjpo"`
- `"hwukqp"`
- `"ixvlrq"`
- `"jywmsr"`
- `"kzxnts"`
- `"layout"`

**示例 2：**

**输入：** words = \["ab","aa","za","aa"\]

**输出：** 2

**解释：**

`words[0] = "ab"` 和 `words[2] = "za"` 是相似的。`words[1] = "aa"` 和 `words[3] = "aa"` 是相似的。

**提示：**

- `1 <= n == words.length <= 105`
- `1 <= m == words[i].length <= 105`
- `1 <= n * m <= 105`
- `words[i]` 仅由小写英文字母组成。

## English Statement

You are given an array `words` of `n` strings. Each string has length `m` and contains only lowercase English letters.

Two strings `s` and `t` are **similar** if we can apply the following operation any number of times (possibly zero times) so that `s` and `t` become **equal**.

- Choose either `s` or `t`.
- Replace **every** letter in the chosen string with the next letter in the alphabet cyclically. The next letter after `'z'` is `'a'`.

Count the number of pairs of indices `(i, j)` such that:

- `i < j`
- `words[i]` and `words[j]` are **similar**.

Return an integer denoting the number of such pairs.

**Example 1:**

**Input:** words = \["fusion","layout"\]

**Output:** 1

**Explanation:**

`words[0] = "fusion"` and `words[1] = "layout"` are similar because we can apply the operation to `"fusion"` 6 times. The string `"fusion"` changes as follows.

- `"fusion"`
- `"gvtjpo"`
- `"hwukqp"`
- `"ixvlrq"`
- `"jywmsr"`
- `"kzxnts"`
- `"layout"`

**Example 2:**

**Input:** words = \["ab","aa","za","aa"\]

**Output:** 2

**Explanation:**

`words[0] = "ab"` and `words[2] = "za"` are similar. `words[1] = "aa"` and `words[3] = "aa"` are similar.

**Constraints:**

- `1 <= n == words.length <= 105`
- `1 <= m == words[i].length <= 105`
- `1 <= n * m <= 105`
- `words[i]` consists only of lowercase English letters.

## Hints

- Two strings are similar if the differences between consecutive characters (mod 26) are the same; normalize each string by shifting its first character to `'a'`.
- Compute a hashable key for each normalized string representing its relative character differences.
- Use a map to count how many strings share the same normalized key.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countPairs(vector<string>& words) {
        
    }
};
```

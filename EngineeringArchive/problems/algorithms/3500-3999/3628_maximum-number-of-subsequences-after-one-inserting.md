---
id: "3628"
slug: "maximum-number-of-subsequences-after-one-inserting"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","dynamic-programming","prefix-sum"]
ac_rate: 40.389543823680164
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-subsequences-after-one-inserting/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-subsequences-after-one-inserting/"
---

# 3628. 插入一个字母的最大子序列数 / Maximum Number of Subsequences After One Inserting

## 中文题目

给你一个由大写英文字母组成的字符串 `s`。

你可以在字符串的 **任意** 位置（包括字符串的开头或结尾）**最多插入一个** 大写英文字母。

返回在 **最多插入一个字母** 后，字符串中可以形成的 `"LCT"` 子序列的 **最大** 数量。

**子序列** 是从另一个字符串中删除某些字符（可以不删除）且不改变剩余字符顺序后得到的一个 **非空** 字符串。

**示例 1：**

**输入：** s = "LMCT"

**输出：** 2

**解释：**

可以在字符串 `s` 的开头插入一个 `"L"`，变为 `"LLMCT"`，其中包含 2 个子序列，分别位于下标 \[0, 3, 4\] 和 \[1, 3, 4\]。

**示例 2：**

**输入：** s = "LCCT"

**输出：** 4

**解释：**

可以在字符串 `s` 的开头插入一个 `"L"`，变为 `"LLCCT"`，其中包含 4 个子序列，分别位于下标 \[0, 2, 4\]、\[0, 3, 4\]、\[1, 2, 4\] 和 \[1, 3, 4\]。

**示例 3：**

**输入：** s = "L"

**输出：** 0

**解释：**

插入一个字母无法获得子序列 `"LCT"`，结果为 0。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由大写英文字母组成。

## English Statement

You are given a string `s` consisting of uppercase English letters.

You are allowed to insert **at most one** uppercase English letter at **any** position (including the beginning or end) of the string.

Return the **maximum** number of `"LCT"` subsequences that can be formed in the resulting string after **at most one insertion**.

**Example 1:**

**Input:** s = "LMCT"

**Output:** 2

**Explanation:**

We can insert a `"L"` at the beginning of the string s to make `"LLMCT"`, which has 2 subsequences, at indices \[0, 3, 4\] and \[1, 3, 4\].

**Example 2:**

**Input:** s = "LCCT"

**Output:** 4

**Explanation:**

We can insert a `"L"` at the beginning of the string s to make `"LLCCT"`, which has 4 subsequences, at indices \[0, 2, 4\], \[0, 3, 4\], \[1, 2, 4\] and \[1, 3, 4\].

**Example 3:**

**Input:** s = "L"

**Output:** 0

**Explanation:**

Since it is not possible to obtain the subsequence `"LCT"` by inserting a single letter, the result is 0.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of uppercase English letters.

## Hints

- Precompute `preL`, `preLC`, `sufT`, and `sufCT` arrays to count L’s, LC’s, T’s, and CT’s at each position.
- Compute `base` as the sum over all i of `preLC[i] * sufT[i]`.
- For each insert position i, compute gains `sufCT[i]` for ‘L’, `preL[i] * sufT[i]` for ‘C’, and `preLC[i]` for ‘T’, and take the maximum of `base` and `base + gain`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numOfSubsequences(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numOfSubsequences(string s) {
        
    }
};
```

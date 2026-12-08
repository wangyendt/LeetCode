---
id: "3292"
slug: "minimum-number-of-valid-strings-to-form-target-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","segment-tree","array","string","binary-search","dynamic-programming","string-matching","hash-function","rolling-hash"]
ac_rate: 56.81930353715382
likes: 38
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-valid-strings-to-form-target-ii/"
---

# 3292. 形成目标字符串需要的最少字符串数 II / Minimum Number of Valid Strings to Form Target II

## 中文题目

给你一个字符串数组 `words` 和一个字符串 `target`。

如果字符串 `x` 是 `words` 中 **任意** 字符串的 前缀，则认为 `x` 是一个 **有效** 字符串。

现计划通过 **连接** 有效字符串形成 `target` ，请你计算并返回需要连接的 **最少** 字符串数量。如果无法通过这种方式形成 `target`，则返回 `-1`。

**示例 1：**

**输入：** words = \["abc","aaaaa","bcdef"\], target = "aabcdabc"

**输出：** 3

**解释：**

target 字符串可以通过连接以下有效字符串形成：

- `words[1]` 的长度为 2 的前缀，即 `"aa"`。
- `words[2]` 的长度为 3 的前缀，即 `"bcd"`。
- `words[0]` 的长度为 3 的前缀，即 `"abc"`。

**示例 2：**

**输入：** words = \["abababab","ab"\], target = "ababaababa"

**输出：** 2

**解释：**

target 字符串可以通过连接以下有效字符串形成：

- `words[0]` 的长度为 5 的前缀，即 `"ababa"`。
- `words[0]` 的长度为 5 的前缀，即 `"ababa"`。

**示例 3：**

**输入：** words = \["abcdef"\], target = "xyz"

**输出：** -1

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 5 * 104`
- 输入确保 `sum(words[i].length) <= 105`.
- `words[i]` 只包含小写英文字母。
- `1 <= target.length <= 5 * 104`
- `target` 只包含小写英文字母。

## English Statement

You are given an array of strings `words` and a string `target`.

A string `x` is called **valid** if `x` is a prefix of **any** string in `words`.

Return the **minimum** number of **valid** strings that can be *concatenated* to form `target`. If it is **not** possible to form `target`, return `-1`.

**Example 1:**

**Input:** words = \["abc","aaaaa","bcdef"\], target = "aabcdabc"

**Output:** 3

**Explanation:**

The target string can be formed by concatenating:

- Prefix of length 2 of `words[1]`, i.e. `"aa"`.
- Prefix of length 3 of `words[2]`, i.e. `"bcd"`.
- Prefix of length 3 of `words[0]`, i.e. `"abc"`.

**Example 2:**

**Input:** words = \["abababab","ab"\], target = "ababaababa"

**Output:** 2

**Explanation:**

The target string can be formed by concatenating:

- Prefix of length 5 of `words[0]`, i.e. `"ababa"`.
- Prefix of length 5 of `words[0]`, i.e. `"ababa"`.

**Example 3:**

**Input:** words = \["abcdef"\], target = "xyz"

**Output:** -1

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 5 * 104`
- The input is generated such that `sum(words[i].length) <= 105`.
- `words[i]` consists only of lowercase English letters.
- `1 <= target.length <= 5 * 104`
- `target` consists only of lowercase English letters.

## Hints

- Let `dp[i]` be the minimum cost to form the prefix of length `i` of `target`.
- Use Rabin-Karp to hash every prefix and store it in a HashSet.
- Use Binary search to find the longest substring starting at index `i` (`target[i..j]`) that has a hash present in the HashSet.
- Inverse Modulo precomputation can optimise hash calculation.
- Use Lazy Segment Tree, or basic Segment Tree to update `dp[i..j]`.
- Is it possible to use two TreeSets to update `dp[i..j]`?

## Similar Questions

- [转换字符串的最小成本 II](https://leetcode.cn/problems/minimum-cost-to-convert-string-ii/) (Hard)
- [最小代价构造字符串](https://leetcode.cn/problems/construct-string-with-minimum-cost/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minValidStrings(self, words: List[str], target: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minValidStrings(vector<string>& words, string target) {
        
    }
};
```

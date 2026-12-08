---
id: "3995"
slug: "minimum-cost-to-convert-string-iii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","string","dynamic-programming"]
ac_rate: 71.88703465982029
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-convert-string-iii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-convert-string-iii/"
---

# 3995. 转换字符串的最小成本 III / Minimum Cost to Convert String III

## 中文题目

给你两个字符串 `source` 和 `target`。

同时给你一个二维字符串数组 `rules`，其中 `rules[i] = [patterni, replacementi]`，以及一个整数数组 `costs`，其中 `costs[i]` 是应用 `rules[i]` 的基本成本。两个数组长度相同。此外，`patterni` 和 `replacementi` 的长度也相同。

你可以 **任意** 次数地应用 **任意** 规则。每次应用规则 `rule[i]` 的过程如下：

- 选择当前字符串的一个下标 `l`，使得从 `l` 到 `l + patterni.length - 1` 的位置范围存在于当前字符串中，并且这些位置中 **没有** 任何一个在之前的规则应用中被使用过。
- 对于 `patterni` 每个下标 `j`，字符 `patterni[j]` 必须 **等于** 当前字符串位置 `l + j` 处的字符，或者是 `'*'`。
- 将该范围内的字符替换为 `replacementi`。替换内容将 **完全** 按照给定的使用，且不包含通配符。
- 这次规则应用的成本是 `costs[i]` **加上** `patterni` 中 `'*'` 字符的数量。
- 一旦某个字符位置在某次规则应用中被使用，它就 **不能** 在 **后续** 的任何规则应用中被再次使用。

因为每个 `patterni` 和 `replacementi` 的长度都相同，所以在每次规则应用之后，字符的位置都会保留。

返回将 `source` 转换为 `target` 所需的 **最小** 总成本。如果无法完成转换，则返回 -1。

**示例 1：**

**输入：** source = "hello", target = "world", rules = \[\["he","wo"\],\["llo","rld"\]\], costs = \[3,4\]

**输出：** 7

**解释：**

- 应用 `rules[0]`，将 `"he"` 替换为 `"wo"`，成本为 3，字符串变为 `"wollo"`。
- 应用 `rules[1]`，将 `"llo"` 替换为 `"rld"`，成本为 4，字符串变为 `"world"`。
- 总成本为 `3 + 4 = 7`。

**示例 2：**

**输入：** source = "cat", target = "dog", rules = \[\["c\*t","dog"\]\], costs = \[2\]

**输出：** 3

**解释：**

- 应用 `rules[0]` 将 `"cat"` 替换为 `"dog"`。通配符 `'*'` 匹配 `'a'`，在基本成本 2 的基础上增加 1。
- 总成本为 `2 + 1 = 3`。

**示例 3：**

**输入：** source = "test", target = "next", rules = \[\["\*e\*t","next"\]\], costs = \[4\]

**输出：** 6

**解释：**

- 应用 `rules[0]` 将 `"test"` 替换为 `"next"`。第一个通配符匹配 `'t'`，第二个通配符匹配 `'s'`，在基本成本 4 的基础上增加 2。
- 总成本为 `4 + 2 = 6`。

**示例 4：**

**输入：** source = "ab", target = "bc", rules = \[\["a\*","bd"\]\], costs = \[9\]

**输出：** -1

**解释：**

没有任何规则应用序列可以将 `source` 转换为 `target`，因此答案是 -1。

**提示：**

- `1 <= source.length, target.length <= 5000`
- `source` 和 `target` 仅由小写英文字母组成。
- `1 <= rules.length == costs.length <= 200`
- `rules[i] = [patterni, replacementi]`
- `1 <= patterni.length == replacementi.length <= 20`
- `patterni` 至少包含一个小写英文字母，且最多包含 5 个 `'*'` 字符。
- `replacementi` 仅包含小写英文字母。
- `1 <= costs[i] <= 1000`

## English Statement

You are given two strings, `source` and `target`.

You are also given a 2D string array `rules`, where `rules[i] = [patterni, replacementi]`, and an integer array `costs`, where `costs[i]` is the base cost of applying `rules[i]`. Both arrays have the same length. Additionally, `patterni` and `replacementi` have the same length.

You may apply **any** rule **any** number of times. Each rule application works as follows:

- Choose an index `l` such that the range of positions from `l` to `l + patterni.length - 1` exists in the current string and **none** of these positions has been used in a previous rule application.
- For each index `j`, the character `patterni[j]` must either be **equal** to the current character at position `l + j`, or be `'*'`.
- Replace the characters in this range with `replacementi`. The replacement is used **exactly** as given and does not contain wildcards.
- The cost of this rule application is `costs[i]` **plus** the number of `'*'` characters in `patterni`.
- Once a character position has been used in a rule application, it **cannot** be used in any **later** rule application.

Since every `patterni` and `replacementi` have the same length, character positions are preserved after every rule application.

Return the **minimum** total cost required to transform `source` into `target`. If it is impossible, return -1.

**Example 1:**

**Input:** source = "hello", target = "world", rules = \[\["he","wo"\],\["llo","rld"\]\], costs = \[3,4\]

**Output:** 7

**Explanation:**

- Apply `rules[0]` to replace `"he"` with `"wo"` at cost 3, so the string becomes `"wollo"`.
- Apply `rules[1]` to replace `"llo"` with `"rld"` at cost 4, so the string becomes `"world"`.
- The total cost is `3 + 4 = 7`.

**Example 2:**

**Input:** source = "cat", target = "dog", rules = \[\["c\*t","dog"\]\], costs = \[2\]

**Output:** 3

**Explanation:**

- Apply `rules[0]` to replace `"cat"` with `"dog"`. The wildcard `'*'` matches `'a'`, adding 1 to the base cost 2.
- The total cost is `2 + 1 = 3`.

**Example 3:**

**Input:** source = "test", target = "next", rules = \[\["\*e\*t","next"\]\], costs = \[4\]

**Output:** 6

**Explanation:**

- Apply `rules[0]` to replace `"test"` with `"next"`. The first wildcard matches `'t'` and the second wildcard matches `'s'`, adding 2 to the base cost 4.
- The total cost is `4 + 2 = 6`.

**Example 4:**

**Input:** source = "ab", target = "bc", rules = \[\["a\*","bd"\]\], costs = \[9\]

**Output:** -1

**Explanation:**

No sequence of rule applications can transform `source` into `target`, so the answer is -1.

**Constraints:**

- `1 <= source.length == target.length <= 5000`
- `source` and `target` consist of lowercase English letters.
- `1 <= rules.length == costs.length <= 200`
- `rules[i] = [patterni, replacementi]`
- `1 <= patterni.length == replacementi.length <= 20`
- `patterni` contains at least one lowercase English letter and at most 5 `'*'` characters.
- `replacementi` contains only lowercase English letters.
- `1 <= costs[i] <= 1000`

## Hints

- Because used ranges cannot overlap and all replacements preserve length, each position is either left unchanged or belongs to exactly one applied rule.
- Use dynamic programming over prefixes. Let `dp[i]` be the minimum cost to transform the first `i` characters of `source` into the first `i` characters of `target`.
- If `source[i] == target[i]`, you may leave position `i` unchanged and update `dp[i + 1]`.
- For each rule starting at position `i`, check whether its pattern matches `source[i..i + len - 1]` using `'*'` as a wildcard, and whether its replacement equals `target[i..i + len - 1]`.
- If both checks pass, update `dp[i + len]` using the rule cost plus the number of `'*'` characters in its pattern.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, source: str, target: str, rules: list[list[str]], costs: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(string source, string target, vector<vector<string>>& rules, vector<int>& costs) {
        
    }
};
```

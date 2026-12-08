---
id: "3213"
slug: "construct-string-with-minimum-cost"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","string","dynamic-programming","suffix-array"]
ac_rate: 25.385831164001488
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/construct-string-with-minimum-cost/"
leetcode_com_url: "https://leetcode.com/problems/construct-string-with-minimum-cost/"
---

# 3213. 最小代价构造字符串 / Construct String with Minimum Cost

## 中文题目

给你一个字符串 `target`、一个字符串数组 `words` 以及一个整数数组 `costs`，这两个数组长度相同。

设想一个空字符串 `s`。

你可以执行以下操作任意次数（包括 **零** 次）：

- 选择一个在范围 `[0, words.length - 1]` 的索引 `i`。
- 将 `words[i]` 追加到 `s`。
- 该操作的成本是 `costs[i]`。

返回使 `s` 等于 `target` 的 **最小** 成本。如果不可能，返回 `-1`。

**示例 1：**

**输入：** target = "abcdef", words = \["abdef","abc","d","def","ef"\], costs = \[100,1,1,10,5\]

**输出：** 7

**解释：**

- 选择索引 1 并以成本 1 将 `"abc"` 追加到 `s`，得到 `s = "abc"`。
- 选择索引 2 并以成本 1 将 `"d"` 追加到 `s`，得到 `s = "abcd"`。
- 选择索引 4 并以成本 5 将 `"ef"` 追加到 `s`，得到 `s = "abcdef"`。

**示例 2：**

**输入：** target = "aaaa", words = \["z","zz","zzz"\], costs = \[1,10,100\]

**输出：** -1

**解释：**

无法使 `s` 等于 `target`，因此返回 -1。

**提示：**

- `1 <= target.length <= 5 * 104`
- `1 <= words.length == costs.length <= 5 * 104`
- `1 <= words[i].length <= target.length`
- 所有 `words[i].length` 的总和小于或等于 `5 * 104`
- `target` 和 `words[i]` 仅由小写英文字母组成。
- `1 <= costs[i] <= 104`

## English Statement

You are given a string `target`, an array of strings `words`, and an integer array `costs`, both arrays of the same length.

Imagine an empty string `s`.

You can perform the following operation any number of times (including **zero**):

- Choose an index `i` in the range `[0, words.length - 1]`.
- Append `words[i]` to `s`.
- The cost of operation is `costs[i]`.

Return the **minimum** cost to make `s` equal to `target`. If it's not possible, return `-1`.

**Example 1:**

**Input:** target = "abcdef", words = \["abdef","abc","d","def","ef"\], costs = \[100,1,1,10,5\]

**Output:** 7

**Explanation:**

The minimum cost can be achieved by performing the following operations:

- Select index 1 and append `"abc"` to `s` at a cost of 1, resulting in `s = "abc"`.
- Select index 2 and append `"d"` to `s` at a cost of 1, resulting in `s = "abcd"`.
- Select index 4 and append `"ef"` to `s` at a cost of 5, resulting in `s = "abcdef"`.

**Example 2:**

**Input:** target = "aaaa", words = \["z","zz","zzz"\], costs = \[1,10,100\]

**Output:** -1

**Explanation:**

It is impossible to make `s` equal to `target`, so we return -1.

**Constraints:**

- `1 <= target.length <= 5 * 104`
- `1 <= words.length == costs.length <= 5 * 104`
- `1 <= words[i].length <= target.length`
- The total sum of `words[i].length` is less than or equal to `5 * 104`.
- `target` and `words[i]` consist only of lowercase English letters.
- `1 <= costs[i] <= 104`

## Hints

- Use Dynamic Programming along with Aho-Corasick or Hashing.

## Similar Questions

- [形成目标字符串需要的最少字符串数 II](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-ii/) (Hard)
- [形成目标字符串需要的最少字符串数 I](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumCost(self, target: str, words: List[str], costs: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumCost(string target, vector<string>& words, vector<int>& costs) {
        
    }
};
```

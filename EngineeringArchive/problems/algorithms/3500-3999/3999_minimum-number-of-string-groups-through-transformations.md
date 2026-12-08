---
id: "3999"
slug: "minimum-number-of-string-groups-through-transformations"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","two-pointers","string"]
ac_rate: 71.26939912455232
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-string-groups-through-transformations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-string-groups-through-transformations/"
---

# 3999. 字符串变换后的最少分组数 / Minimum Number of String Groups Through Transformations

## 中文题目

给你一个字符串数组 `words`。

定义对字符串 `s` 的一次 **变换** 如下：

- 令 `E` 为 `s` 中位于偶数下标处字符组成的 **子序列**。
- 令 `O` 为 `s` 中位于奇数下标处字符组成的 **子序列**。
- 分别将 `E` 和 `O` 向右循环移动 **任意** 个位置，移动次数可以为 0。
- 将移动后的 `E` 中的字符依次放回偶数下标，将移动后的 `O` 中的字符依次放回奇数下标，从而重新构造字符串。

如果一个字符串可以通过 **一次** 变换得到另一个字符串，则称这两个字符串 **等价** 。

将 `words` 划分为 **最少** 数量的组，并满足：

- 每个字符串 **恰好** 属于一个组。
- 同一组中的任意两个字符串都 **等价**。

返回一个整数，表示所需的 **最少** 分组数量。

**子序列** 是指通过删除一个序列中的某些元素或不删除任何元素，并且不改变剩余元素相对顺序后得到的序列。

**示例 1：**

**输入：** words = \["ntgwz","zwntg"\]

**输出：** 1

**解释：**

- 对于 `"ntgwz"`，偶数下标字符组成的子序列为 `"ngz"`，奇数下标字符组成的子序列为 `"tw"`。
- 将 `"ngz"` 向右循环移动 1 位，得到 `"zng"`；将 `"tw"` 向右循环移动 1 位，得到 `"wt"`。
- 重新构造字符串后，得到 `"zwntg"`。
- 因此，这两个字符串等价，可以划分到同一组中。

**示例 2：**

**输入：** words = \["abc","cab","bac","acb","bca","cba"\]

**输出：** 3

**解释：**

这些字符串可以划分为以下各组：

- `["abc","cba"]`
- `["cab","bac"]`
- `["acb","bca"]`

**示例 3：**

**输入：** words = \["leet","abb","bab","deed","edde","code","bba"\]

**输出：** 5

**解释：**

这些字符串可以划分为以下各组：

- `["abb","bba"]`
- `["deed","edde"]`
- `["leet"]`
- `["bab"]`
- `["code"]`

每组中的任意两个字符串都等价。

**提示：**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 5 * 105`
- 所有 `words[i].length` 之和不超过 `5 * 105`。
- `words[i]` 仅由小写英文字母组成。

## English Statement

You are given an array of strings `words`.

Define a **transformation** on a string `s` as follows:

- Let `E` be the subsequence of characters at even indices of `s`.
- Let `O` be the **subsequence** of characters at odd indices of `s`.
- **Independently** cyclically shift `E` and `O` by **any** number of positions to the right, possibly zero.
- Reconstruct the string by placing the shifted `E` characters back into even indices and the shifted `O` characters back into odd indices.

Two strings are **equivalent** if one can be transformed into the other by a **single** transformation.

Partition `words` into the **minimum** number of groups such that:

- Every string belongs to **exactly** one group.
- Every pair of strings in the same group are **equivalent**.

Return an integer denoting the **minimum** number of groups.

**Example 1:**

**Input:** words = \["ntgwz","zwntg"\]

**Output:** 1

**Explanation:**

- For `"ntgwz"`, the even-index subsequence is `"ngz"` and the odd-index subsequence is `"tw"`.
- Shift `"ngz"` right by `1` position to obtain `"zng"`, and shift `"tw"` right by `1` position to obtain `"wt"`.
- After reconstructing the string, we obtain `"zwntg"`.
- Therefore, both strings are equivalent and belong to the same group.

**Example 2:**

**Input:** words = \["abc","cab","bac","acb","bca","cba"\]

**Output:** 3

**Explanation:**

The strings can be partitioned into the following groups:

- `["abc","cba"]`
- `["cab","bac"]`
- `["acb","bca"]`

**Example 3:**

**Input:** words = \["leet","abb","bab","deed","edde","code","bba"\]

**Output:** 5

**Explanation:**

The strings can be partitioned into the following groups:

- `["abb","bba"]`
- `["deed","edde"]`
- `["leet"]`
- `["bab"]`
- `["code"]`

​​​​​​​​​​​​​​All pairs of strings in each group are equivalent.

**Constraints:**

- `1 <= words.length <= 105`
- `1 <= words[i].length <= 5 * 105`
- The sum of `words[i].length` does not exceed `5 * 105`.
- `words[i]` consist of lowercase English letters.

## Hints

- Separate each word into the characters at even indices and the characters at odd indices.
- Two words are equivalent if their even-index subsequences are cyclic shifts of each other and their odd-index subsequences are cyclic shifts of each other.
- For each subsequence, compute a canonical representative of its cyclic rotations, such as its lexicographically smallest cyclic rotation. This can be found efficiently using Booth's algorithm, Duval's algorithm, or even a suffix-array-based approach on the doubled string etc.
- Use the pair of canonical representatives as the signature of the word. The answer is the number of distinct signatures.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumGroups(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumGroups(vector<string>& words) {
        
    }
};
```

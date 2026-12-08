---
id: "3144"
slug: "minimum-substring-partition-of-equal-character-frequency"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","dynamic-programming","counting"]
ac_rate: 65.4110356156201
likes: 48
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-substring-partition-of-equal-character-frequency/"
leetcode_com_url: "https://leetcode.com/problems/minimum-substring-partition-of-equal-character-frequency/"
---

# 3144. 分割字符频率相等的最少子字符串 / Minimum Substring Partition of Equal Character Frequency

## 中文题目

给你一个字符串 `s` ，你需要将它分割成一个或者更多的 **平衡** 子字符串。比方说，`s == "ababcc"` 那么 `("abab", "c", "c")` ，`("ab", "abc", "c")` 和 `("ababcc")` 都是合法分割，但是 `("a", "bab", "cc")` ，`("aba", "bc", "c")` 和 `("ab", "abcc")` 不是，不平衡的子字符串用粗体表示。

请你返回 `s` **最少** 能分割成多少个平衡子字符串。

**注意：**一个 **平衡** 字符串指的是字符串中所有字符出现的次数都相同。

**示例 1：**

**输入：**s = "fabccddg"

**输出：**3

**解释：**

我们可以将 `s` 分割成 3 个子字符串：`("fab, "ccdd", "g")` 或者 `("fabc", "cd", "dg")` 。

**示例 2：**

**输入：**s = "abababaccddb"

**输出：**2

**解释：**

我们可以将 `s` 分割成 2 个子字符串：`("abab", "abaccddb")` 。

**提示：**

- `1 <= s.length <= 1000`
- `s` 只包含小写英文字母。

## English Statement

Given a string `s`, you need to partition it into one or more **balanced** substrings. For example, if `s == "ababcc"` then `("abab", "c", "c")`, `("ab", "abc", "c")`, and `("ababcc")` are all valid partitions, but `("a", "bab", "cc")`, `("aba", "bc", "c")`, and `("ab", "abcc")` are not. The unbalanced substrings are bolded.

Return the **minimum** number of substrings that you can partition `s` into.

**Note:** A **balanced** string is a string where each character in the string occurs the same number of times.

**Example 1:**

**Input:** s = "fabccddg"

**Output:** 3

**Explanation:**

We can partition the string `s` into 3 substrings in one of the following ways: `("fab, "ccdd", "g")`, or `("fabc", "cd", "dg")`.

**Example 2:**

**Input:** s = "abababaccddb"

**Output:** 2

**Explanation:**

We can partition the string `s` into 2 substrings like so: `("abab", "abaccddb")`.

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists only of English lowercase letters.

## Hints

- Let `dp[i]` be the minimum number of partitions for the prefix ending at index `i + 1`.
- `dp[i]` can be calculated as the `min(dp[j])` over all `j` such that `j < i` and `word[j+1…i]` is valid.

## Similar Questions

- [分隔数组以得到最大和](https://leetcode.cn/problems/partition-array-for-maximum-sum/) (Medium)
- [将字符串分割为最少的美丽子字符串](https://leetcode.cn/problems/partition-string-into-minimum-beautiful-substrings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumSubstringsInPartition(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSubstringsInPartition(string s) {
        
    }
};
```

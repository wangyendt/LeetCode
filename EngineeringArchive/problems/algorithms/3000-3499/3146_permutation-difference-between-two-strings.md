---
id: "3146"
slug: "permutation-difference-between-two-strings"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 87.05158208572436
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/permutation-difference-between-two-strings/"
leetcode_com_url: "https://leetcode.com/problems/permutation-difference-between-two-strings/"
---

# 3146. 两个字符串的排列差 / Permutation Difference between Two Strings

## 中文题目

给定两个字符串 `s` 和 `t`，其中每个字符在 `s` 中 **最多** 出现一次，并且 `t` 是 `s` 的一个 **排列**。

`s` 和 `t` 之间的 **排列差** 定义为：对于每个字符，计算它在 `s` 中出现的下标与在 `t` 中出现的下标之差的 **绝对值**，然后将这些绝对值 **求和**。

返回 `s` 和 `t` 之间的 **排列差**。

**示例 1：**

**输入：**s = "abc", t = "bac"

**输出：**2

**解释：**

对于 `s = "abc"` 和 `t = "bac"`，排列差是：

- `"a"` 在 `s` 中的位置与在 `t` 中的位置之差的绝对值。
- `"b"` 在 `s` 中的位置与在 `t` 中的位置之差的绝对值。
- `"c"` 在 `s` 中的位置与在 `t` 中的位置之差的绝对值。

即，`s` 和 `t` 的排列差等于 `|0 - 1| + |1 - 0| + |2 - 2| = 2`。

**示例 2：**

**输入：**s = "abcde", t = "edbac"

**输出：**12

**解释：** `s` 和 `t` 的排列差等于 `|0 - 3| + |1 - 2| + |2 - 4| + |3 - 1| + |4 - 0| = 12`。

**提示：**

- `1 <= s.length <= 26`
- 每个字符在 `s` 中最多出现一次。
- `t` 是 `s` 的一个排列。
- `s` 仅由小写英文字母组成。

## English Statement

You are given two strings `s` and `t` such that every character occurs **at most** once in `s` and `t` is a **permutation** of `s`.

The **permutation difference** between `s` and `t` is defined as the **sum** of the **absolute difference** between the index of the occurrence of each character in `s` and the index of the occurrence of the same character in `t`.

Return the **permutation difference** between `s` and `t`.

**Example 1:**

**Input:** s = "abc", t = "bac"

**Output:** 2

**Explanation:**

For `s = "abc"` and `t = "bac"`, the permutation difference of `s` and `t` is equal to the sum of:

- The absolute difference between the index of the occurrence of `"a"` in `s` and the index of the occurrence of `"a"` in `t`.
- The absolute difference between the index of the occurrence of `"b"` in `s` and the index of the occurrence of `"b"` in `t`.
- The absolute difference between the index of the occurrence of `"c"` in `s` and the index of the occurrence of `"c"` in `t`.

That is, the permutation difference between `s` and `t` is equal to `|0 - 1| + |1 - 0| + |2 - 2| = 2`.

**Example 2:**

**Input:** s = "abcde", t = "edbac"

**Output:** 12

**Explanation:** The permutation difference between `s` and `t` is equal to `|0 - 3| + |1 - 2| + |2 - 4| + |3 - 1| + |4 - 0| = 12`.

**Constraints:**

- `1 <= s.length <= 26`
- Each character occurs at most once in `s`.
- `t` is a permutation of `s`.
- `s` consists only of lowercase English letters.

## Hints

- For each character, find the indices of its occurrences in string `s` then in string `t`.

## Similar Questions

- [找不同](https://leetcode.cn/problems/find-the-difference/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findPermutationDifference(string s, string t) {
        
    }
};
```

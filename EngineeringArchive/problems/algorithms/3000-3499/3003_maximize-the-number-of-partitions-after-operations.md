---
id: "3003"
slug: "maximize-the-number-of-partitions-after-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","string","dynamic-programming","bitmask"]
ac_rate: 46.79020136538351
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-number-of-partitions-after-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-number-of-partitions-after-operations/"
---

# 3003. 执行操作后的最大分割数量 / Maximize the Number of Partitions After Operations

## 中文题目

给定一个字符串 `s` 和一个整数 `k`。

首先，你最多可以更改 `s` 中的 **一处** 下标对应字符为另一个小写英文字母。

之后，执行以下分割操作，直到 `s` 变为 **空串**：

- 选择 `s` 的最长 **前缀**，该前缀最多包含 `k` 个 **不同** 字符。
- 从 `s` 中 **删除** 这个前缀，并将分割数量加一。如果有剩余字符，它们在 `s` 中保持原来的顺序。

返回一个整数，表示在 **最多** 改变一处下标对应字符的情况下，经过操作后得到的最大分割数。

**示例 1：**

**输入：**s = "accca", k = 2

**输出：**3

**解释：**

最好的方式是把 `s[2]` 变为除了 a 和 c 之外的东西，比如 b。然后它变成了 `"acbca"`。

然后我们执行以下操作：

1. 最多包含 2 个不同字符的最长前缀是 `"ac"`，我们删除它然后 `s` 变为 `"bca"`。
2. 现在最多包含 2 个不同字符的最长前缀是 `"bc"`，所以我们删除它然后 `s` 变为 `"a"`。
3. 最后，我们删除 `"a"` 并且 `s` 变成空串，所以该过程结束。

进行操作时，字符串被分成 3 个部分，所以答案是 3。

**示例 2：**

**输入：**s = "aabaab", k = 3

**输出：**1

**解释：**

一开始 `s` 包含 2 个不同的字符，所以无论我们改变哪个， 它最多包含 3 个不同字符，因此最多包含 3 个不同字符的最长前缀始终是所有字符，因此答案是 1。

**示例 3：**

**输入：**s = "xxyz", k = 1

**输出：**4

**解释：**

最好的方式是将 `s[0]` 或 `s[1]` 变为 `s` 中字符以外的东西，例如将 `s[0]` 变为 `w`。

然后 `s` 变为 `"wxyz"`，包含 4 个不同的字符，所以当 `k` 为 1，它将分为 4 个部分。

**提示：**

- `1 <= s.length <= 104`
- `s` 只包含小写英文字母。
- `1 <= k <= 26`

## English Statement

You are given a string `s` and an integer `k`.

First, you are allowed to change **at most** **one** index in `s` to another lowercase English letter.

After that, do the following partitioning operation until `s` is **empty**:

- Choose the **longest** **prefix** of `s` containing at most `k` **distinct** characters.
- **Delete** the prefix from `s` and increase the number of partitions by one. The remaining characters (if any) in `s` maintain their initial order.

Return an integer denoting the **maximum** number of resulting partitions after the operations by optimally choosing at most one index to change.

**Example 1:**

**Input:** s = "accca", k = 2

**Output:** 3

**Explanation:**

The optimal way is to change `s[2]` to something other than a and c, for example, b. then it becomes `"acbca"`.

Then we perform the operations:

1. The longest prefix containing at most 2 distinct characters is `"ac"`, we remove it and `s` becomes `"bca"`.
2. Now The longest prefix containing at most 2 distinct characters is `"bc"`, so we remove it and `s` becomes `"a"`.
3. Finally, we remove `"a"` and `s` becomes empty, so the procedure ends.

Doing the operations, the string is divided into 3 partitions, so the answer is 3.

**Example 2:**

**Input:** s = "aabaab", k = 3

**Output:** 1

**Explanation:**

Initially `s` contains 2 distinct characters, so whichever character we change, it will contain at most 3 distinct characters, so the longest prefix with at most 3 distinct characters would always be all of it, therefore the answer is 1.

**Example 3:**

**Input:** s = "xxyz", k = 1

**Output:** 4

**Explanation:**

The optimal way is to change `s[0]` or `s[1]` to something other than characters in `s`, for example, to change `s[0]` to `w`.

Then `s` becomes `"wxyz"`, which consists of 4 distinct characters, so as `k` is 1, it will divide into 4 partitions.

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists only of lowercase English letters.
- `1 <= k <= 26`

## Hints

- For each position, try to brute-force the replacements.
- To speed up the brute-force solution, we can precompute the following (without changing any index) using prefix sums and binary search:

  - `pref[i]`: The number of resulting partitions from the operations by performing the operations on `s[0:i]`.
  - `suff[i]`: The number of resulting partitions from the operations by performing the operations on `s[i:n - 1]`, where `n == s.length`.
  - `partition_start[i]`: The start index of the partition containing the `ith` index after performing the operations.
- Now, for a position `i`, we can try all possible `25` replacements:  
   For a replacement, using prefix sums and binary search, we need to find the rightmost index, `r`, such that the number of distinct characters in the range `[partition_start[i], r]` is at most `k`.  
   There are `2` cases:

  - `r >= i`: the number of resulting partitions in this case is `1 + pref[partition_start[i] - 1] + suff[r + 1]`.
  - Otherwise, we need to find the rightmost index `r2` such that the number of distinct characters in the range `[r:r2]` is at most `k`. The answer in this case is `2 + pref[partition_start[i] - 1] + suff[r2 + 1]`
- The answer is the maximum among all replacements.

## Similar Questions

- [构建回文串检测](https://leetcode.cn/problems/can-make-palindrome-from-substring/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxPartitionsAfterOperations(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPartitionsAfterOperations(string s, int k) {
        
    }
};
```

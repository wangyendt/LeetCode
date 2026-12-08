---
id: "3884"
slug: "first-matching-character-from-both-ends"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 81.87919463087249
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/first-matching-character-from-both-ends/"
leetcode_com_url: "https://leetcode.com/problems/first-matching-character-from-both-ends/"
---

# 3884. 双端字符匹配 / First Matching Character From Both Ends

## 中文题目

给你一个长度为 `n` 的字符串 `s`，其中只包含小写英文字母。

返回最小的下标 `i`，使得 `s[i] == s[n - i - 1]`。

如果不存在这样的下标，返回 `-1`。

**示例 1：**

**输入：** s = "abcacbd"

**输出：** 1

**解释：**

在下标 `i = 1` 处，`s[1]` 和 `s[5]` 的值均为 `'b'`。

没有更小的下标满足条件，因此答案是 1。

**示例 2：**

**输入：** s = "abc"

**输出：** 1

**解释：**

​​​​​​​在下标 `i = 1` 处，左右对应位置重合，因此字符均为 `'b'`。

没有更小的下标满足条件，因此答案是 1。

**示例 3：**

**输入：** s = "abcdab"

**输出：** -1

**解释：**

​​​​​​​对于每个下标 `i`，位置 `i` 和 `n - i - 1` 的字符均不相同。

因此，不存在有效下标，答案是 `-1`。

**提示：**

- `1 <= n == s.length <= 100`
- `s` 仅包含小写英文字母。

## English Statement

You are given a string `s` of length `n` consisting of lowercase English letters.

Return the smallest index `i` such that `s[i] == s[n - i - 1]`.

If no such index exists, return -1.

**Example 1:**

**Input:** s = "abcacbd"

**Output:** 1

**Explanation:**

At index `i = 1`, `s[1]` and `s[5]` are both `'b'`.

No smaller index satisfies the condition, so the answer is 1.

**Example 2:**

**Input:** s = "abc"

**Output:** 1

**Explanation:**

​​​​​​​At index `i = 1`, the two compared positions coincide, so both characters are `'b'`.

No smaller index satisfies the condition, so the answer is 1.

**Example 3:**

**Input:** s = "abcdab"

**Output:** -1

**Explanation:**

​​​​​​​For every index `i`, the characters at positions `i` and `n - i - 1` are different.

Therefore, no valid index exists, so the answer is -1.

**Constraints:**

- `1 <= n == s.length <= 100`
- `s` consists of lowercase English letters.

## Hints

- Use two pointers

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int firstMatchingIndex(string s) {
        
    }
};
```

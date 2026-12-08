---
id: "3223"
slug: "minimum-length-of-string-after-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 45.66326530612245
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-length-of-string-after-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-length-of-string-after-operations/"
---

# 3223. 操作后字符串的最短长度 / Minimum Length of String After Operations

## 中文题目

给你一个字符串 `s` 。

你需要对 `s` 执行以下操作 **任意** 次：

- 选择一个下标 `i` ，满足 `s[i]` 左边和右边都 **至少** 有一个字符与它相同。
- 删除 `i` **左边** 离它 **最近** 的 `s[i]` 字符。
- 删除 `i` **右边** 离它 **最近** 的 `s[i]` 字符。

请你返回执行完所有操作后， `s` 的 **最短** 长度。

**示例 1：**

**输入：**s = "abaacbcbb"

**输出：**5

**解释：**  
 我们执行以下操作：

- 选择下标 2 ，然后删除下标 0 和 3 处的字符，得到 `s = "bacbcbb"` 。
- 选择下标 3 ，然后删除下标 0 和 5 处的字符，得到 `s = "acbcb"` 。

**示例 2：**

**输入：**s = "aa"

**输出：**2

**解释：**  
 无法对字符串进行任何操作，所以返回初始字符串的长度。

**提示：**

- `1 <= s.length <= 2 * 105`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s`.

You can perform the following process on `s` **any** number of times:

- Choose an index `i` in the string such that there is **at least** one character to the left of index `i` that is equal to `s[i]`, and **at least** one character to the right that is also equal to `s[i]`.
- Delete the **closest** occurrence of `s[i]` located to the **left** of `i`.
- Delete the **closest** occurrence of `s[i]` located to the **right** of `i`.

Return the **minimum** length of the final string `s` that you can achieve.

**Example 1:**

**Input:** s = "abaacbcbb"

**Output:** 5

**Explanation:**  
 We do the following operations:

- Choose index 2, then remove the characters at indices 0 and 3. The resulting string is `s = "bacbcbb"`.
- Choose index 3, then remove the characters at indices 0 and 5. The resulting string is `s = "acbcb"`.

**Example 2:**

**Input:** s = "aa"

**Output:** 2

**Explanation:**  
 We cannot perform any operations, so we return the length of the original string.

**Constraints:**

- `1 <= s.length <= 2 * 105`
- `s` consists only of lowercase English letters.

## Hints

- Only the frequency of each character matters in finding the final answer.
- If a character occurs less than 3 times, we cannot perform any process with it.
- Suppose there is a character that occurs at least 3 times in the string, we can repeatedly delete two of these characters until there are at most 2 occurrences left of it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumLength(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumLength(string s) {
        
    }
};
```

---
id: "3557"
slug: "find-maximum-number-of-non-intersecting-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","dynamic-programming"]
ac_rate: 48.563060589419734
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-maximum-number-of-non-intersecting-substrings/"
leetcode_com_url: "https://leetcode.com/problems/find-maximum-number-of-non-intersecting-substrings/"
---

# 3557. 不相交子字符串的最大数量 / Find Maximum Number of Non Intersecting Substrings

## 中文题目

给你一个字符串 `word`。

返回以 **首尾字母相同** 且 **长度至少为 4** 的 **不相交子字符串** 的最大数量。

**子字符串** 是字符串中连续的 **非空** 字符序列。

**示例 1：**

**输入：** word = "abcdeafdef"

**输出：** 2

**解释：**

两个子字符串是 `"abcdea"` 和 `"fdef"`。

**示例 2：**

**输入：** word = "bcdaaaab"

**输出：** 1

**解释：**

唯一的子字符串是 `"aaaa"`。注意我们 **不能** 同时选择 `"bcdaaaab"`，因为它和另一个子字符串有重叠。

**提示：**

- `1 <= word.length <= 2 * 105`
- `word` 仅由小写英文字母组成。

## English Statement

You are given a string `word`.

Return the **maximum** number of non-intersecting **substrings** of word that are at **least** four characters long and start and end with the same letter.

**Example 1:**

**Input:** word = "abcdeafdef"

**Output:** 2

**Explanation:**

The two substrings are `"abcdea"` and `"fdef"`.

**Example 2:**

**Input:** word = "bcdaaaab"

**Output:** 1

**Explanation:**

The only substring is `"aaaa"`. Note that we cannot **also** choose `"bcdaaaab"` since it intersects with the other substring.

**Constraints:**

- `1 <= word.length <= 2 * 105`
- `word` consists only of lowercase English letters.

## Hints

- Can we solve the problem using Dynamic Programming?
- For each character `c`, store all occurrence indices in order
- At each position `i`, let `j` be the first index of `word[i]`; if `i - j >= 3`, we can form substring `[j, i]`
- For each index, also store the maximum for **any** substring ending before that index in the dp.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxSubstrings(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSubstrings(string word) {
        
    }
};
```

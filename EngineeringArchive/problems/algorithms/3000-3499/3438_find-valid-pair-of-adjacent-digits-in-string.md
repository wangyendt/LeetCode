---
id: "3438"
slug: "find-valid-pair-of-adjacent-digits-in-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 74.83079526226734
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-valid-pair-of-adjacent-digits-in-string/"
leetcode_com_url: "https://leetcode.com/problems/find-valid-pair-of-adjacent-digits-in-string/"
---

# 3438. 找到字符串中合法的相邻数字 / Find Valid Pair of Adjacent Digits in String

## 中文题目

给你一个只包含数字的字符串 `s` 。如果 `s` 中两个 **相邻** 的数字满足以下条件，我们称它们是 **合法的** ：

- 前面的数字 **不等于** 第二个数字。
- 两个数字在 `s` 中出现的次数 **恰好** 分别等于这个数字本身。

请你从左到右遍历字符串 `s` ，并返回最先找到的 **合法** 相邻数字。如果这样的相邻数字不存在，请你返回一个空字符串。

**示例 1：**

**输入：**s = "2523533"

**输出：**"23"

**解释：**

数字 `'2'` 出现 2 次，数字 `'3'` 出现 3 次。`"23"` 中每个数字在 `s` 中出现的次数都恰好分别等于数字本身。所以输出 `"23"` 。

**示例 2：**

**输入：**s = "221"

**输出：**"21"

**解释：**

数字 `'2'` 出现 2 次，数字 `'1'` 出现 1 次。所以输出 `"21"` 。

**示例 3：**

**输入：**s = "22"

**输出：**""

**解释：**

没有合法的相邻数字。

**提示：**

- `2 <= s.length <= 100`
- `s` 只包含 `'1'` 到 `'9'` 的数字。

## English Statement

You are given a string `s` consisting only of digits. A **valid pair** is defined as two **adjacent** digits in `s` such that:

- The first digit is **not equal** to the second.
- Each digit in the pair appears in `s` **exactly** as many times as its numeric value.

Return the first **valid pair** found in the string `s` when traversing from left to right. If no valid pair exists, return an empty string.

**Example 1:**

**Input:** s = "2523533"

**Output:** "23"

**Explanation:**

Digit `'2'` appears 2 times and digit `'3'` appears 3 times. Each digit in the pair `"23"` appears in `s` exactly as many times as its numeric value. Hence, the output is `"23"`.

**Example 2:**

**Input:** s = "221"

**Output:** "21"

**Explanation:**

Digit `'2'` appears 2 times and digit `'1'` appears 1 time. Hence, the output is `"21"`.

**Example 3:**

**Input:** s = "22"

**Output:** ""

**Explanation:**

There are no valid adjacent pairs.

**Constraints:**

- `2 <= s.length <= 100`
- `s` only consists of digits from `'1'` to `'9'`.

## Hints

- Use a HashMap to count the frequency of each digit.

## Similar Questions

- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)
- [存在重复元素](https://leetcode.cn/problems/contains-duplicate/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findValidPair(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string findValidPair(string s) {
        
    }
};
```

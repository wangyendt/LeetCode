---
id: "3803"
slug: "count-residue-prefixes"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 75.89346687912588
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-residue-prefixes/"
leetcode_com_url: "https://leetcode.com/problems/count-residue-prefixes/"
---

# 3803. 统计残差前缀 / Count Residue Prefixes

## 中文题目

给你一个仅由小写英文字母组成的字符串 `s`。

如果字符串 `s` 的某个 **前缀** 中 **不同字符的数量** 等于 `len(prefix) % 3`，则该前缀被称为**残差前缀**（residue）。

返回字符串 `s` 中 **残差前缀** 的数量。

字符串的 **前缀** 是一个 **非空子字符串**，从字符串的开头起始并延伸到任意位置。

**示例 1：**

**输入:** s = "abc"

**输出:** 2

**解释:**​​​​​​​

- 前缀 `"a"` 有 1 个不同字符，且长度模 3 为 1，因此它是一个残差前缀。
- 前缀 `"ab"` 有 2 个不同字符，且长度模 3 为 2，因此它是一个残差前缀。
- 前缀 `"abc"` 不满足条件，因此不是残差前缀。

因此，答案是 2。

**示例 2：**

**输入:** s = "dd"

**输出:** 1

**解释:**​​​​​​​

- 前缀 `"d"` 有 1 个不同字符，且长度模 3 为 1，因此它是一个残差前缀。
- 前缀 `"dd"` 有 1 个不同字符，但长度模 3 为 2，因此它不是残差前缀。

因此，答案是 1。

**示例 3：**

**输入:** s = "bob"

**输出:** 2

**解释:**

- 前缀 `"b"` 有 1 个不同字符，且长度模 3 为 1，因此它是一个残差前缀。
- 前缀 `"bo"` 有 2 个不同字符，且长度模 3 为 2，因此它是一个残差前缀。
- 前缀 `"bob"` 不满足条件。

因此，答案是 2。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅包含小写英文字母。

## English Statement

You are given a string `s` consisting only of lowercase English letters.

A **prefix** of `s` is called a **residue** if the number of **distinct characters** in the **prefix** is equal to `len(prefix) % 3`.

Return the count of **residue** prefixes in `s`.

A **prefix** of a string is a **non-empty substring** that starts from the beginning of the string and extends to any point within it.

**Example 1:**

**Input:** s = "abc"

**Output:** 2

**Explanation:**​​​​​​​

- Prefix `"a"` has 1 distinct character and length modulo 3 is 1, so it is a residue.
- Prefix `"ab"` has 2 distinct characters and length modulo 3 is 2, so it is a residue.
- Prefix `"abc"` does not satisfy the condition. Thus, the answer is 2.

**Example 2:**

**Input:** s = "dd"

**Output:** 1

**Explanation:**

- Prefix `"d"` has 1 distinct character and length modulo 3 is 1, so it is a residue.
- Prefix `"dd"` has 1 distinct character but length modulo 3 is 2, so it is not a residue. Thus, the answer is 1.

**Example 3:**

**Input:** s = "bob"

**Output:** 2

**Explanation:**

- Prefix `"b"` has 1 distinct character and length modulo 3 is 1, so it is a residue.
- Prefix `"bo"` has 2 distinct characters and length mod 3 is 2, so it is a residue. Thus, the answer is 2.

**Constraints:**

- `1 <= s.length <= 100`
- `s` contains only lowercase English letters.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def residuePrefixes(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int residuePrefixes(string s) {
        
    }
};
```

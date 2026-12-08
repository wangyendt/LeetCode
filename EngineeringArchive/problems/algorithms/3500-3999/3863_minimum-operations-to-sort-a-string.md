---
id: "3863"
slug: "minimum-operations-to-sort-a-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 39.92407758900051
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-sort-a-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-sort-a-string/"
---

# 3863. 将一个字符串排序的最小操作次数 / Minimum Operations to Sort a String

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

在一次操作中，你可以选择 `s` 的任意 **子字符串**（但 **不能** 是整个字符串），并将其按 **非降序字母顺序** 进行 **排序**。

返回使 `s` 按 **非降序** 排列所需的 **最小** 操作次数。如果无法做到，则返回 -1。

**示例 1：**

**输入：** s = "dog"

**输出：** 1

**解释：**

- 将子字符串 `"og"` 排序为 `"go"`。
- 现在，`s = "dgo"`，已按升序排列。因此，答案是 1。

**示例 2：**

**输入：** s = "card"

**输出：** 2

**解释：**

- 将子字符串 `"car"` 排序为 `"acr"`，得到 `s = "acrd"`。
- 将子字符串 `"rd"` 排序为 `"dr"`，得到 `s = "acdr"`，已按升序排列。因此，答案是 2。

**示例 3：**

**输入：** s = "gf"

**输出：** -1

**解释：**

- 在给定提示下，无法对 `s` 进行排序。因此，答案是 -1。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

In one operation, you can select any **substring** of `s` that is **not** the entire string and **sort** it in **non-descending alphabetical** order.

Return the **minimum** number of operations required to make `s` sorted in **non-descending** order. If it is not possible, return -1.

**Example 1:**

**Input:** s = "dog"

**Output:** 1

**Explanation:**​​​​​​​

- Sort substring `"og"` to `"go"`.
- Now, `s = "dgo"`, which is sorted in ascending order. Thus, the answer is 1.

**Example 2:**

**Input:** s = "card"

**Output:** 2

**Explanation:**

- Sort substring `"car"` to `"acr"`, so `s = "acrd"`.
- Sort substring `"rd"` to `"dr"`, making `s = "acdr"`, which is sorted in ascending order. Thus, the answer is 2.

**Example 3:**

**Input:** s = "gf"

**Output:** -1

**Explanation:**

- It is impossible to sort `s` under the given constraints. Thus, the answer is -1.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only lowercase English letters.

## Hints

- If `s` is already sorted, answer is `0`.
- Let `mn` be the minimum char and `mx` be the maximum char; if `mn` appears at the beginning (not whole string) or `mx` appears at the end (not whole string), answer is `1`.
- If `s` cannot be transformed into a sorted string, return `-1`.
- If no `mn` exists in any proper prefix and no `mx` exists in any proper suffix, answer is `3`; otherwise answer is `2`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(string s) {
        
    }
};
```

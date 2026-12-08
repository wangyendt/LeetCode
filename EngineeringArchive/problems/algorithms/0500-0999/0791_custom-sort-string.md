---
id: "791"
slug: "custom-sort-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sorting"]
ac_rate: 74.37125383195814
likes: 217
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/custom-sort-string/"
leetcode_com_url: "https://leetcode.com/problems/custom-sort-string/"
---

# 791. 自定义字符串排序 / Custom Sort String

## 中文题目

给定两个字符串 `order` 和 `s` 。`order` 的所有字母都是 **唯一** 的，并且预先按照一些自定义的顺序排序。

对 `s` 的字符进行置换，使其与排序的 `order` 相匹配。更具体地说，如果在 `order` 中的字符 `x` 出现字符 `y` 之前，那么在排列后的字符串中， `x` 也应该出现在 `y` 之前。

返回 *满足这个性质的 `s` 的任意一种排列* 。

**示例 1：**

**输入：**  order = "cba", s = "abcd"

**输出：**  "cbad"

**解释：** `"a"`，`"b"`，`"c"` 在 `order` 中出现，所以 `"a"`，`"b"`，`"c"` 的顺序应该是 `"c"`，`"b"`，和 `"a"`。

由于 `"d"` 没有在 `order` 中出现，它可以在返回字符串的任意位置。`"dcba"`，`"cdba"`，`"cbda"` 也是合法的输出。

**示例 2：**

**输入：**  order = "bcafg", s = "abcd"

**输出：**  "bcad"

**解释：**`order` 中的字符 `"b"`、`"c"` 和 `"a"` 决定了 `s` 中字符的顺序。`s` 中的字符 `"d"` 没有出现在 `order` 中，因此其位置是可变的。

按照 `order` 中的出现顺序，`"b"`、`"c"` 和 `"a"` 应该按 `"b"`、`"c"`、`"a"` 的顺序排列。`"d"` 可以放在任何位置，因为它不受顺序限制。输出 `"bcad"` 正确遵循了这一规则。其他排列如 `"dbca"` 或 `"bcda"` 也是合法的，只要 `"b"`、`"c"`、`"a"` 的顺序保持不变。

**提示:**

- `1 <= order.length <= 26`
- `1 <= s.length <= 200`
- `order` 和 `s` 由小写英文字母组成
- `order` 中的所有字符都 **不同**

## English Statement

You are given two strings `order` and `s`. All the characters of `order` are **unique** and were sorted in some custom order previously.

Permute the characters of `s` so that they match the order that `order` was sorted. More specifically, if a character `x` occurs before a character `y` in `order`, then `x` should occur before `y` in the permuted string.

Return *any permutation of* `s` *that satisfies this property*.

**Example 1:**

**Input:**   order = "cba", s = "abcd"

**Output:**   "cbad"

**Explanation:**  `"a"`, `"b"`, `"c"` appear in order, so the order of `"a"`, `"b"`, `"c"` should be `"c"`, `"b"`, and `"a"`.

Since `"d"` does not appear in `order`, it can be at any position in the returned string. `"dcba"`, `"cdba"`, `"cbda"` are also valid outputs.

**Example 2:**

**Input:**   order = "bcafg", s = "abcd"

**Output:**   "bcad"

**Explanation:**  The characters `"b"`, `"c"`, and `"a"` from `order` dictate the order for the characters in `s`. The character `"d"` in `s` does not appear in `order`, so its position is flexible.

Following the order of appearance in `order`, `"b"`, `"c"`, and `"a"` from `s` should be arranged as `"b"`, `"c"`, `"a"`. `"d"` can be placed at any position since it's not in order. The output `"bcad"` correctly follows this rule. Other arrangements like `"dbca"` or `"bcda"` would also be valid, as long as `"b"`, `"c"`, `"a"` maintain their order.

**Constraints:**

- `1 <= order.length <= 26`
- `1 <= s.length <= 200`
- `order` and `s` consist of lowercase English letters.
- All the characters of `order` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [根据第 K 场考试的分数排序](https://leetcode.cn/problems/sort-the-students-by-their-kth-score/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def customSortString(self, order: str, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string customSortString(string order, string s) {
        
    }
};
```

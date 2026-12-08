---
id: "3606"
slug: "coupon-code-validator"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","string","sorting"]
ac_rate: 68.38552214779041
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/coupon-code-validator/"
leetcode_com_url: "https://leetcode.com/problems/coupon-code-validator/"
---

# 3606. 优惠券校验器 / Coupon Code Validator

## 中文题目

给你三个长度为 `n` 的数组，分别描述 `n` 个优惠券的属性：`code`、`businessLine` 和 `isActive`。其中，第 `i` 个优惠券具有以下属性：

- `code[i]`：一个 **字符串**，表示优惠券的标识符。
- `businessLine[i]`：一个 **字符串**，表示优惠券所属的业务类别。
- `isActive[i]`：一个 **布尔值**，表示优惠券是否当前有效。

当以下所有条件都满足时，优惠券被认为是 **有效的** ：

1. `code[i]` 不能为空，并且仅由字母数字字符（a-z、A-Z、0-9）和下划线（`_`）组成。
2. `businessLine[i]` 必须是以下四个类别之一：`"electronics"`、`"grocery"`、`"pharmacy"`、`"restaurant"`。
3. `isActive[i]` 为 **true** 。

返回所有 **有效优惠券的标识符** 组成的数组，按照以下规则排序：

- 先按照其 **businessLine** 的顺序排序：`"electronics"`、`"grocery"`、`"pharmacy"`、`"restaurant"`。
- 在每个类别内，再按照 **标识符的字典序（升序）**排序。

**示例 1：**

**输入：** code = \["SAVE20","","PHARMA5","SAVE@20"\], businessLine = \["restaurant","grocery","pharmacy","restaurant"\], isActive = \[true,true,true,true\]

**输出：** \["PHARMA5","SAVE20"\]

**解释：**

- 第一个优惠券有效。
- 第二个优惠券的标识符为空（无效）。
- 第三个优惠券有效。
- 第四个优惠券的标识符包含特殊字符 `@`（无效）。

**示例 2：**

**输入：** code = \["GROCERY15","ELECTRONICS\_50","DISCOUNT10"\], businessLine = \["grocery","electronics","invalid"\], isActive = \[false,true,true\]

**输出：** \["ELECTRONICS\_50"\]

**解释：**

- 第一个优惠券无效，因为它未激活。
- 第二个优惠券有效。
- 第三个优惠券无效，因为其业务类别无效。

**提示：**

- `n == code.length == businessLine.length == isActive.length`
- `1 <= n <= 100`
- `0 <= code[i].length, businessLine[i].length <= 100`
- `code[i]` 和 `businessLine[i]` 由可打印的 ASCII 字符组成。
- `isActive[i]` 的值为 `true` 或 `false`。

## English Statement

You are given three arrays of length `n` that describe the properties of `n` coupons: `code`, `businessLine`, and `isActive`. The ` ith  `coupon has:

- `code[i]`: a **string** representing the coupon identifier.
- `businessLine[i]`: a **string** denoting the business category of the coupon.
- `isActive[i]`: a **boolean** indicating whether the coupon is currently active.

A coupon is considered **valid** if all of the following conditions hold:

1. `code[i]` is non-empty and consists only of alphanumeric characters (a-z, A-Z, 0-9) and underscores (`_`).
2. `businessLine[i]` is one of the following four categories: `"electronics"`, `"grocery"`, `"pharmacy"`, `"restaurant"`.
3. `isActive[i]` is **true**.

Return an array of the **codes** of all valid coupons, **sorted** first by their **businessLine** in the order: `"electronics"`, `"grocery"`, `"pharmacy", "restaurant"`, and then by **code** in lexicographical (ascending) order within each category.

**Example 1:**

**Input:** code = \["SAVE20","","PHARMA5","SAVE@20"\], businessLine = \["restaurant","grocery","pharmacy","restaurant"\], isActive = \[true,true,true,true\]

**Output:** \["PHARMA5","SAVE20"\]

**Explanation:**

- First coupon is valid.
- Second coupon has empty code (invalid).
- Third coupon is valid.
- Fourth coupon has special character `@` (invalid).

**Example 2:**

**Input:** code = \["GROCERY15","ELECTRONICS\_50","DISCOUNT10"\], businessLine = \["grocery","electronics","invalid"\], isActive = \[false,true,true\]

**Output:** \["ELECTRONICS\_50"\]

**Explanation:**

- First coupon is inactive (invalid).
- Second coupon is valid.
- Third coupon has invalid business line (invalid).

**Constraints:**

- `n == code.length == businessLine.length == isActive.length`
- `1 <= n <= 100`
- `0 <= code[i].length, businessLine[i].length <= 100`
- `code[i]` and `businessLine[i]` consist of printable ASCII characters.
- `isActive[i]` is either `true` or `false`.

## Hints

- Filter out any coupon where `isActive[i]` is false, `code[i]` is empty or contains non‑alphanumeric/underscore chars, or `businessLine[i]` is not in the allowed set
- Store each remaining coupon as a pair `(businessLine[i], code[i])`
- Define a priority map, e.g. `{"electronics":0, "grocery":1, "pharmacy":2, "restaurant":3}`
- Sort the list of pairs by `(priority[businessLine], code)` and return the `code` values in order

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> validateCoupons(vector<string>& code, vector<string>& businessLine, vector<bool>& isActive) {
        
    }
};
```

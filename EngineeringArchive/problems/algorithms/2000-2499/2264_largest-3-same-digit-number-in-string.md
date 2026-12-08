---
id: "2264"
slug: "largest-3-same-digit-number-in-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 70.12529143052107
likes: 43
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-3-same-digit-number-in-string/"
leetcode_com_url: "https://leetcode.com/problems/largest-3-same-digit-number-in-string/"
---

# 2264. 字符串中最大的 3 位相同数字 / Largest 3-Same-Digit Number in String

## 中文题目

给你一个字符串 `num` ，表示一个大整数。如果一个整数满足下述所有条件，则认为该整数是一个 **优质整数** ：

- 该整数是 `num` 的一个长度为 `3` 的 **子字符串** 。
- 该整数由唯一一个数字重复 `3` 次组成。

以字符串形式返回 **最大的优质整数** 。如果不存在满足要求的整数，则返回一个空字符串 `""` 。

**注意：**

- **子字符串** 是字符串中的一个连续字符序列。
- `num` 或优质整数中可能存在 **前导零** 。

**示例 1：**

```
输入：num = "6777133339"
输出："777"
解释：num 中存在两个优质整数："777" 和 "333" 。
"777" 是最大的那个，所以返回 "777" 。
```

**示例 2：**

```
输入：num = "2300019"
输出："000"
解释："000" 是唯一一个优质整数。
```

**示例 3：**

```
输入：num = "42352338"
输出：""
解释：不存在长度为 3 且仅由一个唯一数字组成的整数。因此，不存在优质整数。
```

**提示：**

- `3 <= num.length <= 1000`
- `num` 仅由数字（`0` - `9`）组成

## English Statement

You are given a string `num` representing a large integer. An integer is **good** if it meets the following conditions:

- It is a **substring** of `num` with length `3`.
- It consists of only one unique digit.

Return *the **maximum good** integer as a **string** or an empty string* `""` *if no such integer exists*.

Note:

- A **substring** is a contiguous sequence of characters within a string.
- There may be **leading zeroes** in `num` or a good integer.

**Example 1:**

```
Input: num = "6777133339"
Output: "777"
Explanation: There are two distinct good integers: "777" and "333".
"777" is the largest, so we return "777".
```

**Example 2:**

```
Input: num = "2300019"
Output: "000"
Explanation: "000" is the only good integer.
```

**Example 3:**

```
Input: num = "42352338"
Output: ""
Explanation: No substring of length 3 consists of only one unique digit. Therefore, there are no good integers.
```

**Constraints:**

- `3 <= num.length <= 1000`
- `num` only consists of digits.

## Hints

- We can sequentially check if “999”, “888”, “777”, … , “000” exists in num in that order. The first to be found is the maximum good integer.
- If we cannot find any of the above integers, we return an empty string “”.

## Similar Questions

- [字符串中的最大奇数](https://leetcode.cn/problems/largest-odd-number-in-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def largestGoodInteger(self, num: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestGoodInteger(string num) {
        
    }
};
```

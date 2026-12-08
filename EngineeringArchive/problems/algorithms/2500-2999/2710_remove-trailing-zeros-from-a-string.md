---
id: "2710"
slug: "remove-trailing-zeros-from-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 84.39409026077128
likes: 32
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-trailing-zeros-from-a-string/"
leetcode_com_url: "https://leetcode.com/problems/remove-trailing-zeros-from-a-string/"
---

# 2710. 移除字符串中的尾随零 / Remove Trailing Zeros From a String

## 中文题目

给你一个用字符串表示的正整数 `num` ，请你以字符串形式返回不含尾随零的整数 `num` 。

**示例 1：**

```
输入：num = "51230100"
输出："512301"
解释：整数 "51230100" 有 2 个尾随零，移除并返回整数 "512301" 。
```

**示例 2：**

```
输入：num = "123"
输出："123"
解释：整数 "123" 不含尾随零，返回整数 "123" 。
```

**提示：**

- `1 <= num.length <= 1000`
- `num` 仅由数字 `0` 到 `9` 组成
- `num` 不含前导零

## English Statement

Given a **positive** integer `num` represented as a string, return *the integer* `num` *without trailing zeros as a string*.

**Example 1:**

```
Input: num = "51230100"
Output: "512301"
Explanation: Integer "51230100" has 2 trailing zeros, we remove them and return integer "512301".
```

**Example 2:**

```
Input: num = "123"
Output: "123"
Explanation: Integer "123" has no trailing zeros, we return integer "123".
```

**Constraints:**

- `1 <= num.length <= 1000`
- `num` consists of only digits.
- `num` doesn't have any leading zeros.

## Hints

- Find the last non-zero digit in num.

## Similar Questions

- [检查按位或是否存在尾随零](https://leetcode.cn/problems/check-if-bitwise-or-has-trailing-zeros/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeTrailingZeros(string num) {
        
    }
};
```

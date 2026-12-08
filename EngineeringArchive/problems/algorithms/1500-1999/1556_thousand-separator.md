---
id: "1556"
slug: "thousand-separator"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 57.40852819807428
likes: 33
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/thousand-separator/"
leetcode_com_url: "https://leetcode.com/problems/thousand-separator/"
---

# 1556. 千位分隔数 / Thousand Separator

## 中文题目

给你一个整数 `n`，请你每隔三位添加点（即 "." 符号）作为千位分隔符，并将结果以字符串格式返回。

**示例 1：**

```
输入：n = 987
输出："987"
```

**示例 2：**

```
输入：n = 1234
输出："1.234"
```

**示例 3：**

```
输入：n = 123456789
输出："123.456.789"
```

**示例 4：**

```
输入：n = 0
输出："0"
```

**提示：**

- `0 <= n < 2^31`

## English Statement

Given an integer `n`, add a dot (".") as the thousands separator and return it in string format.

**Example 1:**

```
Input: n = 987
Output: "987"
```

**Example 2:**

```
Input: n = 1234
Output: "1.234"
```

**Constraints:**

- `0 <= n <= 231 - 1`

## Hints

- Scan from the back of the integer and use dots to connect blocks with length 3 except the last block.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def thousandSeparator(self, n: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string thousandSeparator(int n) {
        
    }
};
```

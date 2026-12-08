---
id: "1017"
slug: "convert-to-base-2"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 66.14046445230152
likes: 238
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/convert-to-base-2/"
leetcode_com_url: "https://leetcode.com/problems/convert-to-base-2/"
---

# 1017. 负二进制转换 / Convert to Base -2

## 中文题目

给你一个整数 `n` ，以二进制字符串的形式返回该整数的 **负二进制（`base -2`）**表示。

**注意，**除非字符串就是 `"0"`，否则返回的字符串中不能含有前导零。

**示例 1：**

```
输入：n = 2
输出："110"
解释：(-2)2 + (-2)1 = 2
```

**示例 2：**

```
输入：n = 3
输出："111"
解释：(-2)2 + (-2)1 + (-2)0 = 3
```

**示例 3：**

```
输入：n = 4
输出："100"
解释：(-2)2 = 4
```

**提示：**

- `0 <= n <= 109`

## English Statement

Given an integer `n`, return *a binary string representing its representation in base* `-2`.

**Note** that the returned string should not have leading zeros unless the string is `"0"`.

**Example 1:**

```
Input: n = 2
Output: "110"
Explantion: (-2)2 + (-2)1 = 2
```

**Example 2:**

```
Input: n = 3
Output: "111"
Explantion: (-2)2 + (-2)1 + (-2)0 = 3
```

**Example 3:**

```
Input: n = 4
Output: "100"
Explantion: (-2)2 = 4
```

**Constraints:**

- `0 <= n <= 109`

## Hints

- Figure out whether you need the ones digit placed or not, then shift by two.

## Similar Questions

- [加密数字](https://leetcode.cn/problems/encode-number/) (Medium)
- [将日期转换为二进制表示](https://leetcode.cn/problems/convert-date-to-binary/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def baseNeg2(self, n: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string baseNeg2(int n) {
        
    }
};
```

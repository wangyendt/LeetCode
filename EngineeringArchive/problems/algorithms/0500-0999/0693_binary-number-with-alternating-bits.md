---
id: "693"
slug: "binary-number-with-alternating-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 66.35965275961703
likes: 269
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-number-with-alternating-bits/"
leetcode_com_url: "https://leetcode.com/problems/binary-number-with-alternating-bits/"
---

# 693. 交替位二进制数 / Binary Number with Alternating Bits

## 中文题目

给定一个正整数，检查它的二进制表示是否总是 0、1 交替出现：换句话说，就是二进制表示中相邻两位的数字永不相同。

**示例 1：**

```
输入：n = 5
输出：true
解释：5 的二进制表示是：101
```

**示例 2：**

```
输入：n = 7
输出：false
解释：7 的二进制表示是：111.
```

**示例 3：**

```
输入：n = 11
输出：false
解释：11 的二进制表示是：1011.
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

Given a positive integer, check whether it has alternating bits: namely, if two adjacent bits will always have different values.

**Example 1:**

```
Input: n = 5
Output: true
Explanation: The binary representation of 5 is: 101
```

**Example 2:**

```
Input: n = 7
Output: false
Explanation: The binary representation of 7 is: 111.
```

**Example 3:**

```
Input: n = 11
Output: false
Explanation: The binary representation of 11 is: 1011.
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasAlternatingBits(int n) {
        
    }
};
```

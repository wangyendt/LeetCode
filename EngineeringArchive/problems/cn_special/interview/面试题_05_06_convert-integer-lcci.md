---
id: "面试题 05.06"
slug: "convert-integer-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation"]
ac_rate: 51.55233960443801
likes: 63
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/convert-integer-lcci/"
leetcode_com_url: "https://leetcode.com/problems/convert-integer-lcci/"
---

# 面试题 05.06. 整数转换 / Convert Integer LCCI

## 中文题目

整数转换。编写一个函数，确定需要改变几个位才能将整数 A 转成整数 B。

**示例 1：**

```
 输入：A = 29 （或者 0b11101）, B = 15（或者 0b01111）
 输出：2
```

**示例 2：**

```
 输入：A = 1，B = 2
 输出：2
```

**提示:**

1. A，B范围在\[-2147483648, 2147483647\]之间

## English Statement

Write a function to determine the number of bits you would need to flip to convert integer A to integer B.

**Example1:**

```
 Input: A = 29 (0b11101), B = 15 (0b01111)
 Output: 2
```

**Example2:**

```
 Input: A = 1，B = 2
 Output: 2
```

**Note:**

1. `-2147483648 <= A, B <= 2147483647`

## Hints

- 你要怎样计算两个数字之间有多少位不同？
- 想想异或表示什么。如果你把a异或b，那么结果中哪里是1？哪里是0？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def convertInteger(self, A: int, B: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int convertInteger(int A, int B) {
        
    }
};
```

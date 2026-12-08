---
id: "面试题 05.03"
slug: "reverse-bits-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation","dynamic-programming"]
ac_rate: 38.306371608841154
likes: 125
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-bits-lcci/"
leetcode_com_url: "https://leetcode.com/problems/reverse-bits-lcci/"
---

# 面试题 05.03. 翻转数位 / Reverse Bits LCCI

## 中文题目

给定一个32位整数 `num`，你可以将一个数位从0变为1。请编写一个程序，找出你能够获得的最长的一串1的长度。

**示例 1：**

```
输入: num = 1775(110111011112)
输出: 8
```

**示例 2：**

```
输入: num = 7(01112)
输出: 4
```

## English Statement

You have an integer and you can flip exactly one bit from a 0 to a 1. Write code to find the length of the longest sequence of 1s you could create.

**Example 1:**

```
Input: num = 1775(110111011112)
Output: 8
```

**Example 2:**

```
Input: num = 7(01112)
Output: 4
```

## Hints

- 先试试蛮力解法。你能尝试一切可能性吗？
- 把0翻转到1可以合并两个1 的序列，但只有在这两个序列仅被一个0分隔时才可以。
- 每个序列都可以通过与邻近的序列合并或者直接翻转紧挨着的0来增加其长度。你只需要找到最好的选择。
- 尝试用线性时间、单次扫描和O(1) 空间完成它。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reverseBits(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reverseBits(int num) {
        
    }
};
```

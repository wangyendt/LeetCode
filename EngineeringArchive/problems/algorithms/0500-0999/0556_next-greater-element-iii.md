---
id: "556"
slug: "next-greater-element-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","two-pointers","string"]
ac_rate: 37.11399416723569
likes: 388
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/next-greater-element-iii/"
leetcode_com_url: "https://leetcode.com/problems/next-greater-element-iii/"
---

# 556. 下一个更大元素 III / Next Greater Element III

## 中文题目

给你一个正整数 `n` ，请你找出符合条件的最小整数，其由重新排列 `n` 中存在的每位数字组成，并且其值大于 `n` 。如果不存在这样的正整数，则返回 `-1` 。

**注意** ，返回的整数应当是一个 **32 位整数** ，如果存在满足题意的答案，但不是 **32 位整数** ，同样返回 `-1` 。

**示例 1：**

```
输入：n = 12
输出：21
```

**示例 2：**

```
输入：n = 21
输出：-1
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

Given a positive integer `n`, find *the smallest integer which has exactly the same digits existing in the integer* `n` *and is greater in value than* `n`. If no such positive integer exists, return `-1`.

**Note** that the returned integer should fit in **32-bit integer**, if there is a valid answer but it does not fit in **32-bit integer**, return `-1`.

**Example 1:**

```
Input: n = 12
Output: 21
```

**Example 2:**

```
Input: n = 21
Output: -1
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/) (Easy)
- [下一个更大元素 II](https://leetcode.cn/problems/next-greater-element-ii/) (Medium)
- [下个由相同数字构成的回文串](https://leetcode.cn/problems/next-palindrome-using-same-digits/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def nextGreaterElement(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nextGreaterElement(int n) {
        
    }
};
```

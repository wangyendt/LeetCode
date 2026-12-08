---
id: "201"
slug: "bitwise-and-of-numbers-range"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 56.67281074819694
likes: 603
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/bitwise-and-of-numbers-range/"
leetcode_com_url: "https://leetcode.com/problems/bitwise-and-of-numbers-range/"
---

# 201. 数字范围按位与 / Bitwise AND of Numbers Range

## 中文题目

给你两个整数 `left` 和 `right` ，表示区间 `[left, right]` ，返回此区间内所有数字 **按位与** 的结果（包含 `left` 、`right` 端点）。

**示例 1：**

```
输入：left = 5, right = 7
输出：4
```

**示例 2：**

```
输入：left = 0, right = 0
输出：0
```

**示例 3：**

```
输入：left = 1, right = 2147483647
输出：0
```

**提示：**

- `0 <= left <= right <= 231 - 1`

## English Statement

Given two integers `left` and `right` that represent the range `[left, right]`, return *the bitwise AND of all numbers in this range, inclusive*.

**Example 1:**

```
Input: left = 5, right = 7
Output: 4
```

**Example 2:**

```
Input: left = 0, right = 0
Output: 0
```

**Example 3:**

```
Input: left = 1, right = 2147483647
Output: 0
```

**Constraints:**

- `0 <= left <= right <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int rangeBitwiseAnd(int left, int right) {
        
    }
};
```

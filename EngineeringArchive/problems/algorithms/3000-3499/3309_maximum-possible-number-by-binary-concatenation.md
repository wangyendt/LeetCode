---
id: "3309"
slug: "maximum-possible-number-by-binary-concatenation"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","enumeration"]
ac_rate: 69.28309785452643
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-possible-number-by-binary-concatenation/"
leetcode_com_url: "https://leetcode.com/problems/maximum-possible-number-by-binary-concatenation/"
---

# 3309. 连接二进制表示可形成的最大数值 / Maximum Possible Number by Binary Concatenation

## 中文题目

给你一个长度为 `3` 的整数数组 `nums`。

现以某种顺序 **连接** 数组 `nums` 中所有元素的 **二进制表示** ，请你返回可以由这种方法形成的 **最大** 数值。

**注意** 任何数字的二进制表示 **不含** 前导零。

**示例 1:**

**输入:** nums = \[1,2,3\]

**输出:** 30

**解释:**

按照顺序 `[3, 1, 2]` 连接数字的二进制表示，得到结果 `"11110"`，这是 30 的二进制表示。

**示例 2:**

**输入:** nums = \[2,8,16\]

**输出:** 1296

**解释:**

按照顺序 `[2, 8, 16]` 连接数字的二进制表述，得到结果 `"10100010000"`，这是 1296 的二进制表示。

**提示:**

- `nums.length == 3`
- `1 <= nums[i] <= 127`

## English Statement

You are given an array of integers `nums` of size 3.

Return the **maximum** possible number whose *binary representation* can be formed by **concatenating** the *binary representation* of **all** elements in `nums` in some order.

**Note** that the binary representation of any number *does not* contain leading zeros.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 30

**Explanation:**

Concatenate the numbers in the order `[3, 1, 2]` to get the result `"11110"`, which is the binary representation of 30.

**Example 2:**

**Input:** nums = \[2,8,16\]

**Output:** 1296

**Explanation:**

Concatenate the numbers in the order `[2, 8, 16]` to get the result `"10100010000"`, which is the binary representation of 1296.

**Constraints:**

- `nums.length == 3`
- `1 <= nums[i] <= 127`

## Hints

- How many possible concatenation orders are there?

## Similar Questions

- [连接连续二进制数字](https://leetcode.cn/problems/concatenation-of-consecutive-binary-numbers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxGoodNumber(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxGoodNumber(vector<int>& nums) {
        
    }
};
```

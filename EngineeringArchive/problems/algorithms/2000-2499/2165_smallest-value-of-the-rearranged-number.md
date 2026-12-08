---
id: "2165"
slug: "smallest-value-of-the-rearranged-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","sorting"]
ac_rate: 56.54887747911004
likes: 21
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/smallest-value-of-the-rearranged-number/"
leetcode_com_url: "https://leetcode.com/problems/smallest-value-of-the-rearranged-number/"
---

# 2165. 重排数字的最小值 / Smallest Value of the Rearranged Number

## 中文题目

给你一个整数 `num` 。**重排** `num` 中的各位数字，使其值 **最小化** 且不含 **任何** 前导零。

返回不含前导零且值最小的重排数字。

注意，重排各位数字后，`num` 的符号不会改变。

**示例 1：**

```
输入：num = 310
输出：103
解释：310 中各位数字的可行排列有：013、031、103、130、301、310 。
不含任何前导零且值最小的重排数字是 103 。
```

**示例 2：**

```
输入：num = -7605
输出：-7650
解释：-7605 中各位数字的部分可行排列为：-7650、-6705、-5076、-0567。
不含任何前导零且值最小的重排数字是 -7650 。
```

**提示：**

- `-1015 <= num <= 1015`

## English Statement

You are given an integer `num.` **Rearrange** the digits of `num` such that its value is **minimized** and it does not contain **any** leading zeros.

Return *the rearranged number with minimal value*.

Note that the sign of the number does not change after rearranging the digits.

**Example 1:**

```
Input: num = 310
Output: 103
Explanation: The possible arrangements for the digits of 310 are 013, 031, 103, 130, 301, 310. 
The arrangement with the smallest value that does not contain any leading zeros is 103.
```

**Example 2:**

```
Input: num = -7605
Output: -7650
Explanation: Some possible arrangements for the digits of -7605 are -7650, -6705, -5076, -0567.
The arrangement with the smallest value that does not contain any leading zeros is -7650.
```

**Constraints:**

- `-1015 <= num <= 1015`

## Hints

- For positive numbers, the leading digit should be the smallest nonzero digit. Then the remaining digits follow in ascending order.
- For negative numbers, the digits should be arranged in descending order.

## Similar Questions

- [最大数](https://leetcode.cn/problems/largest-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestNumber(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long smallestNumber(long long num) {
        
    }
};
```

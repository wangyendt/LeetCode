---
id: "477"
slug: "total-hamming-distance"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 61.65078877840753
likes: 325
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/total-hamming-distance/"
leetcode_com_url: "https://leetcode.com/problems/total-hamming-distance/"
---

# 477. 汉明距离总和 / Total Hamming Distance

## 中文题目

两个整数的 [汉明距离](https://baike.baidu.com/item/%E6%B1%89%E6%98%8E%E8%B7%9D%E7%A6%BB/475174?fr=aladdin) 指的是这两个数字的二进制数对应位不同的数量。

给你一个整数数组 `nums`，请你计算并返回 `nums` 中任意两个数之间 **汉明距离的总和** 。

**示例 1：**

```
输入：nums = [4,14,2]
输出：6
解释：在二进制表示中，4 表示为 0100 ，14 表示为 1110 ，2表示为 0010 。（这样表示是为了体现后四位之间关系）
所以答案为：
HammingDistance(4, 14) + HammingDistance(4, 2) + HammingDistance(14, 2) = 2 + 2 + 2 = 6
```

**示例 2：**

```
输入：nums = [4,14,4]
输出：4
```

**提示：**

- `1 <= nums.length <= 104`
- `0 <= nums[i] <= 109`
- 给定输入的对应答案符合 **32-bit** 整数范围

## English Statement

The [Hamming distance](https://en.wikipedia.org/wiki/Hamming_distance) between two integers is the number of positions at which the corresponding bits are different.

Given an integer array `nums`, return *the sum of **Hamming distances** between all the pairs of the integers in* `nums`.

**Example 1:**

```
Input: nums = [4,14,2]
Output: 6
Explanation: In binary representation, the 4 is 0100, 14 is 1110, and 2 is 0010 (just
showing the four bits relevant in this case).
The answer will be:
HammingDistance(4, 14) + HammingDistance(4, 2) + HammingDistance(14, 2) = 2 + 2 + 2 = 6.
```

**Example 2:**

```
Input: nums = [4,14,4]
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 104`
- `0 <= nums[i] <= 109`
- The answer for the given input will fit in a **32-bit** integer.

## Hints

_No hints available._

## Similar Questions

- [汉明距离](https://leetcode.cn/problems/hamming-distance/) (Easy)
- [所有数对中数位差之和](https://leetcode.cn/problems/sum-of-digit-differences-of-all-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def totalHammingDistance(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int totalHammingDistance(vector<int>& nums) {
        
    }
};
```

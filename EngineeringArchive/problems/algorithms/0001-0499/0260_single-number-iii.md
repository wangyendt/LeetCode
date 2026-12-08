---
id: "260"
slug: "single-number-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 69.39250201763335
likes: 990
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/single-number-iii/"
leetcode_com_url: "https://leetcode.com/problems/single-number-iii/"
---

# 260. 只出现一次的数字 III / Single Number III

## 中文题目

给你一个整数数组 `nums`，其中恰好有两个元素只出现一次，其余所有元素均出现两次。 找出只出现一次的那两个元素。你可以按 **任意顺序** 返回答案。

你必须设计并实现线性时间复杂度的算法且仅使用常量额外空间来解决此问题。

**示例 1：**

```
输入：nums = [1,2,1,3,2,5]
输出：[3,5]
解释：[5, 3] 也是有效的答案。
```

**示例 2：**

```
输入：nums = [-1,0]
输出：[-1,0]
```

**示例 3：**

```
输入：nums = [0,1]
输出：[1,0]
```

**提示：**

- `2 <= nums.length <= 3 * 104`
- `-231 <= nums[i] <= 231 - 1`
- 除两个只出现一次的整数外，`nums` 中的其他数字都出现两次

## English Statement

Given an integer array `nums`, in which exactly two elements appear only once and all the other elements appear exactly twice. Find the two elements that appear only once. You can return the answer in **any order**.

You must write an algorithm that runs in linear runtime complexity and uses only constant extra space.

**Example 1:**

```
Input: nums = [1,2,1,3,2,5]
Output: [3,5]
Explanation:  [5, 3] is also a valid answer.
```

**Example 2:**

```
Input: nums = [-1,0]
Output: [-1,0]
```

**Example 3:**

```
Input: nums = [0,1]
Output: [1,0]
```

**Constraints:**

- `2 <= nums.length <= 3 * 104`
- `-231 <= nums[i] <= 231 - 1`
- Each integer in `nums` will appear twice, only two integers will appear once.

## Hints

_No hints available._

## Similar Questions

- [只出现一次的数字](https://leetcode.cn/problems/single-number/) (Easy)
- [只出现一次的数字 II](https://leetcode.cn/problems/single-number-ii/) (Medium)
- [找出前缀异或的原始数组](https://leetcode.cn/problems/find-the-original-array-of-prefix-xor/) (Medium)
- [求出出现两次数字的 XOR 值](https://leetcode.cn/problems/find-the-xor-of-numbers-which-appear-twice/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> singleNumber(vector<int>& nums) {
        
    }
};
```

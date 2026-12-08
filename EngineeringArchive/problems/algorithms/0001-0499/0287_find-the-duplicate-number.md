---
id: "287"
slug: "find-the-duplicate-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","two-pointers","binary-search","floyds-cycle-finding-algorithm","pigeonhole-principle"]
ac_rate: 68.25809251608224
likes: 2854
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-duplicate-number/"
leetcode_com_url: "https://leetcode.com/problems/find-the-duplicate-number/"
---

# 287. 寻找重复数 / Find the Duplicate Number

## 中文题目

给定一个包含 `n + 1` 个整数的数组 `nums` ，其数字都在 `[1, n]` 范围内（包括 `1` 和 `n`），可知至少存在一个重复的整数。

假设 `nums` 只有 **一个重复的整数** ，返回 **这个重复的数** 。

你设计的解决方案必须 **不修改** 数组 `nums` 且只用常量级 `O(1)` 的额外空间。

**示例 1：**

```
输入：nums = [1,3,4,2,2]
输出：2
```

**示例 2：**

```
输入：nums = [3,1,3,4,2]
输出：3
```

**示例 3 :**

```
输入：nums = [3,3,3,3,3]
输出：3
```

**提示：**

- `1 <= n <= 105`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- `nums` 中 **只有一个整数** 出现 **两次或多次** ，其余整数均只出现 **一次**

**进阶：**

- 如何证明 `nums` 中至少存在一个重复的数字?
- 你可以设计一个线性级时间复杂度 `O(n)` 的解决方案吗？

## English Statement

Given an array of integers `nums` containing `n + 1` integers where each integer is in the range `[1, n]` inclusive.

There is only **one repeated number** in `nums`, return *this repeated number*.

You must solve the problem **without** modifying the array `nums` and using only constant extra space.

**Example 1:**

```
Input: nums = [1,3,4,2,2]
Output: 2
```

**Example 2:**

```
Input: nums = [3,1,3,4,2]
Output: 3
```

**Example 3:**

```
Input: nums = [3,3,3,3,3]
Output: 3
```

**Constraints:**

- `1 <= n <= 105`
- `nums.length == n + 1`
- `1 <= nums[i] <= n`
- All the integers in `nums` appear only **once** except for **precisely one integer** which appears **two or more** times.

**Follow up:**

- How can we prove that at least one duplicate number must exist in `nums`?
- Can you solve the problem in linear runtime complexity?

## Hints

_No hints available._

## Similar Questions

- [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) (Hard)
- [只出现一次的数字](https://leetcode.cn/problems/single-number/) (Easy)
- [环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii/) (Medium)
- [丢失的数字](https://leetcode.cn/problems/missing-number/) (Easy)
- [错误的集合](https://leetcode.cn/problems/set-mismatch/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        
    }
};
```

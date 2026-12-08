---
id: "2963"
slug: "count-the-number-of-good-partitions"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","combinatorics"]
ac_rate: 54.61749168460184
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-good-partitions/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-good-partitions/"
---

# 2963. 统计好分割方案的数目 / Count the Number of Good Partitions

## 中文题目

给你一个下标从 **0** 开始、由 **正整数** 组成的数组 `nums`。

将数组分割成一个或多个 **连续** 子数组，如果不存在包含了相同数字的两个子数组，则认为是一种 **好分割方案** 。

返回 `nums` 的 **好分割方案** 的 **数目**。

由于答案可能很大，请返回答案对 `109 + 7` **取余** 的结果。

**示例 1：**

```
输入：nums = [1,2,3,4]
输出：8
解释：有 8 种 好分割方案 ：([1], [2], [3], [4]), ([1], [2], [3,4]), ([1], [2,3], [4]), ([1], [2,3,4]), ([1,2], [3], [4]), ([1,2], [3,4]), ([1,2,3], [4]) 和 ([1,2,3,4]) 。
```

**示例 2：**

```
输入：nums = [1,1,1,1]
输出：1
解释：唯一的 好分割方案 是：([1,1,1,1]) 。
```

**示例 3：**

```
输入：nums = [1,2,1,3]
输出：2
解释：有 2 种 好分割方案 ：([1,2,1], [3]) 和 ([1,2,1,3]) 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** array `nums` consisting of **positive** integers.

A partition of an array into one or more **contiguous** subarrays is called **good** if no two subarrays contain the same number.

Return *the **total number** of good partitions of* `nums`.

Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: nums = [1,2,3,4]
Output: 8
Explanation: The 8 possible good partitions are: ([1], [2], [3], [4]), ([1], [2], [3,4]), ([1], [2,3], [4]), ([1], [2,3,4]), ([1,2], [3], [4]), ([1,2], [3,4]), ([1,2,3], [4]), and ([1,2,3,4]).
```

**Example 2:**

```
Input: nums = [1,1,1,1]
Output: 1
Explanation: The only possible good partition is: ([1,1,1,1]).
```

**Example 3:**

```
Input: nums = [1,2,1,3]
Output: 2
Explanation: The 2 possible good partitions are: ([1,2,1], [3]) and ([1,2,1,3]).
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- If a segment contains a value, it must contain all occurrences of the same value.
- Partition the array into segments making each one as short as possible. This can be achieved by two-pointers or using a Set.
- If we have `m` segments, we can arbitrarily group the neighboring segments. How many ways are there to group these `m` segments?

## Similar Questions

- [检查数组是否存在有效划分](https://leetcode.cn/problems/check-if-there-is-a-valid-partition-for-the-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfGoodPartitions(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfGoodPartitions(vector<int>& nums) {
        
    }
};
```

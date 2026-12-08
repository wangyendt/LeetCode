---
id: "930"
slug: "binary-subarrays-with-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum","sliding-window"]
ac_rate: 61.12294453437846
likes: 402
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-subarrays-with-sum/"
leetcode_com_url: "https://leetcode.com/problems/binary-subarrays-with-sum/"
---

# 930. 和相同的二元子数组 / Binary Subarrays With Sum

## 中文题目

给你一个二元数组 `nums` ，和一个整数 `goal` ，请你统计并返回有多少个和为 `goal` 的 **非空** 子数组。

**子数组** 是数组的一段连续部分。

**示例 1：**

```
输入：nums = [1,0,1,0,1], goal = 2
输出：4
解释：
有 4 个满足题目要求的子数组：[1,0,1]、[1,0,1,0]、[0,1,0,1]、[1,0,1]
```

**示例 2：**

```
输入：nums = [0,0,0,0,0], goal = 0
输出：15
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `nums[i]` 不是 `0` 就是 `1`
- `0 <= goal <= nums.length`

## English Statement

Given a binary array `nums` and an integer `goal`, return *the number of non-empty **subarrays** with a sum* `goal`.

A **subarray** is a contiguous part of the array.

**Example 1:**

```
Input: nums = [1,0,1,0,1], goal = 2
Output: 4
Explanation: The 4 subarrays are bolded and underlined below:
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
[1,0,1,0,1]
```

**Example 2:**

```
Input: nums = [0,0,0,0,0], goal = 0
Output: 15
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `nums[i]` is either `0` or `1`.
- `0 <= goal <= nums.length`

## Hints

- Can you transform the problem into finding two prefix sums whose difference equals `goal`?
- While iterating through the array, keep track of how many times each prefix sum has appeared so far.
- If the current prefix sum is `curr`, how many previous prefix sums equal to `curr - goal` exist?

## Similar Questions

- [统计得分小于 K 的子数组数目](https://leetcode.cn/problems/count-subarrays-with-score-less-than-k/) (Hard)
- [将数组划分成若干好子数组的方式](https://leetcode.cn/problems/ways-to-split-array-into-good-subarrays/) (Medium)
- [找出所有稳定的二进制数组 I](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-i/) (Medium)
- [找出所有稳定的二进制数组 II](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSubarraysWithSum(vector<int>& nums, int goal) {
        
    }
};
```

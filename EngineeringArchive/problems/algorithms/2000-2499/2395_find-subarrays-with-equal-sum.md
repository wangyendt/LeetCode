---
id: "2395"
slug: "find-subarrays-with-equal-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 75.96051529353166
likes: 61
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-subarrays-with-equal-sum/"
leetcode_com_url: "https://leetcode.com/problems/find-subarrays-with-equal-sum/"
---

# 2395. 和相等的子数组 / Find Subarrays With Equal Sum

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，判断是否存在 **两个** 长度为 `2` 的子数组且它们的 **和** 相等。注意，这两个子数组起始位置的下标必须 **不相同** 。

如果这样的子数组存在，请返回 `true`，否则返回 `false` 。

**子数组** 是一个数组中一段连续非空的元素组成的序列。

**示例 1：**

```
输入：nums = [4,2,4]
输出：true
解释：元素为 [4,2] 和 [2,4] 的子数组有相同的和 6 。
```

**示例 2：**

```
输入：nums = [1,2,3,4,5]
输出：false
解释：没有长度为 2 的两个子数组和相等。
```

**示例 3：**

```
输入：nums = [0,0,0]
输出：true
解释：子数组 [nums[0],nums[1]] 和 [nums[1],nums[2]] 的和相等，都为 0 。
注意即使子数组的元素相同，这两个子数组也视为不相同的子数组，因为它们在原数组中的起始位置不同。
```

**提示：**

- `2 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

## English Statement

Given a **0-indexed** integer array `nums`, determine whether there exist **two** subarrays of length `2` with **equal** sum. Note that the two subarrays must begin at **different** indices.

Return `true` *if these subarrays exist, and* `false` *otherwise.*

A **subarray** is a contiguous non-empty sequence of elements within an array.

**Example 1:**

```
Input: nums = [4,2,4]
Output: true
Explanation: The subarrays with elements [4,2] and [2,4] have the same sum of 6.
```

**Example 2:**

```
Input: nums = [1,2,3,4,5]
Output: false
Explanation: No two subarrays of size 2 have the same sum.
```

**Example 3:**

```
Input: nums = [0,0,0]
Output: true
Explanation: The subarrays [nums[0],nums[1]] and [nums[1],nums[2]] have the same sum of 0. 
Note that even though the subarrays have the same content, the two subarrays are considered different because they are in different positions in the original array.
```

**Constraints:**

- `2 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

## Hints

- Use a counter to keep track of the subarray sums.
- Use a hashset to check if any two sums are equal.

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)
- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [找两个和为目标值且不重叠的子数组](https://leetcode.cn/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findSubarrays(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool findSubarrays(vector<int>& nums) {
        
    }
};
```

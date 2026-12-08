---
id: "162"
slug: "find-peak-element"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 50.04504996569911
likes: 1538
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-peak-element/"
leetcode_com_url: "https://leetcode.com/problems/find-peak-element/"
---

# 162. 寻找峰值 / Find Peak Element

## 中文题目

峰值元素是指其值严格大于左右相邻值的元素。

给你一个整数数组 `nums`，找到峰值元素并返回其索引。数组可能包含多个峰值，在这种情况下，返回 **任何一个峰值** 所在位置即可。

你可以假设 `nums[-1] = nums[n] = -∞` 。

你必须实现时间复杂度为 `O(log n)` 的算法来解决此问题。

**示例 1：**

```
输入：nums = [1,2,3,1]
输出：2
解释：3 是峰值元素，你的函数应该返回其索引 2。
```

**示例 2：**

```
输入：nums = [1,2,1,3,5,6,4]
输出：1 或 5 
解释：你的函数可以返回索引 1，其峰值元素为 2；
     或者返回索引 5， 其峰值元素为 6。
```

**提示：**

- `1 <= nums.length <= 1000`
- `-231 <= nums[i] <= 231 - 1`
- 对于所有有效的 `i` 都有 `nums[i] != nums[i + 1]`

## English Statement

A peak element is an element that is strictly greater than its neighbors.

Given a **0-indexed** integer array `nums`, find a peak element, and return its index. If the array contains multiple peaks, return the index to **any of the peaks**.

You may imagine that `nums[-1] = nums[n] = -∞`. In other words, an element is always considered to be strictly greater than a neighbor that is outside the array.

You must write an algorithm that runs in `O(log n)` time.

**Example 1:**

```
Input: nums = [1,2,3,1]
Output: 2
Explanation: 3 is a peak element and your function should return the index number 2.
```

**Example 2:**

```
Input: nums = [1,2,1,3,5,6,4]
Output: 5
Explanation: Your function can return either index number 1 where the peak element is 2, or index number 5 where the peak element is 6.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-231 <= nums[i] <= 231 - 1`
- `nums[i] != nums[i + 1]` for all valid `i`.

## Hints

_No hints available._

## Similar Questions

- [山脉数组的峰顶索引](https://leetcode.cn/problems/peak-index-in-a-mountain-array/) (Medium)
- [寻找峰值 II](https://leetcode.cn/problems/find-a-peak-element-ii/) (Medium)
- [通过倒水操作让所有的水桶所含水量相等](https://leetcode.cn/problems/pour-water-between-buckets-to-make-water-levels-equal/) (Medium)
- [统计数组中峰和谷的数量](https://leetcode.cn/problems/count-hills-and-valleys-in-an-array/) (Easy)
- [找出峰值](https://leetcode.cn/problems/find-the-peaks/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findPeakElement(vector<int>& nums) {
        
    }
};
```

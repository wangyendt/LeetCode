---
id: "1671"
slug: "minimum-number-of-removals-to-make-mountain-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search","dynamic-programming"]
ac_rate: 50.35501393607715
likes: 162
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-removals-to-make-mountain-array/"
---

# 1671. 得到山形数组的最少删除次数 / Minimum Number of Removals to Make Mountain Array

## 中文题目

我们定义 `arr` 是 **山形数组** 当且仅当它满足：

- `arr.length >= 3`
- 存在某个下标 `i` （**从 0 开始**） 满足 `0 < i < arr.length - 1` 且：

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

给你整数数组 `nums`​ ，请你返回将 `nums` 变成 **山形状数组** 的​ **最少** 删除次数。

**示例 1：**

```
输入：nums = [1,3,1]
输出：0
解释：数组本身就是山形数组，所以我们不需要删除任何元素。
```

**示例 2：**

```
输入：nums = [2,1,1,5,6,2,3,1]
输出：3
解释：一种方法是将下标为 0，1 和 5 的元素删除，剩余元素为 [1,5,6,3,1] ，是山形数组。
```

**提示：**

- `3 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- 题目保证 `nums` 删除一些元素后一定能得到山形数组。

## English Statement

You may recall that an array `arr` is a **mountain array** if and only if:

- `arr.length >= 3`
- There exists some index `i` (**0-indexed**) with `0 < i < arr.length - 1` such that:

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

Given an integer array `nums`​​​, return *the **minimum** number of elements to remove to make* `nums​​​` *a **mountain array**.*

**Example 1:**

```
Input: nums = [1,3,1]
Output: 0
Explanation: The array itself is a mountain array so we do not need to remove any elements.
```

**Example 2:**

```
Input: nums = [2,1,1,5,6,2,3,1]
Output: 3
Explanation: One solution is to remove the elements at indices 0, 1, and 5, making the array nums = [1,5,6,3,1].
```

**Constraints:**

- `3 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- It is guaranteed that you can make a mountain array out of `nums`.

## Hints

- Think the opposite direction instead of minimum elements to remove the maximum mountain subsequence
- Think of LIS it's kind of close

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [数组中的最长山脉](https://leetcode.cn/problems/longest-mountain-in-array/) (Medium)
- [山脉数组的峰顶索引](https://leetcode.cn/problems/peak-index-in-a-mountain-array/) (Medium)
- [有效的山脉数组](https://leetcode.cn/problems/valid-mountain-array/) (Easy)
- [山脉数组中查找目标值](https://leetcode.cn/problems/find-in-mountain-array/) (Hard)
- [美丽塔 II](https://leetcode.cn/problems/beautiful-towers-ii/) (Medium)
- [美丽塔 I](https://leetcode.cn/problems/beautiful-towers-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumMountainRemovals(vector<int>& nums) {
        
    }
};
```

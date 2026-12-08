---
id: "795"
slug: "number-of-subarrays-with-bounded-maximum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 58.58504948192553
likes: 417
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/"
leetcode_com_url: "https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/"
---

# 795. 区间子数组个数 / Number of Subarrays with Bounded Maximum

## 中文题目

给你一个整数数组 `nums` 和两个整数：`left` 及 `right` 。找出 `nums` 中连续、非空且其中最大元素在范围 `[left, right]` 内的子数组，并返回满足条件的子数组的个数。

生成的测试用例保证结果符合 **32-bit** 整数范围。

**示例 1：**

```
输入：nums = [2,1,4,3], left = 2, right = 3
输出：3
解释：满足条件的三个子数组：[2], [2, 1], [3]
```

**示例 2：**

```
输入：nums = [2,9,2,5,6], left = 2, right = 8
输出：7
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= left <= right <= 109`

## English Statement

Given an integer array `nums` and two integers `left` and `right`, return *the number of contiguous non-empty **subarrays** such that the value of the maximum array element in that subarray is in the range* `[left, right]`.

The test cases are generated so that the answer will fit in a **32-bit** integer.

**Example 1:**

```
Input: nums = [2,1,4,3], left = 2, right = 3
Output: 3
Explanation: There are three subarrays that meet the requirements: [2], [2, 1], [3].
```

**Example 2:**

```
Input: nums = [2,9,2,5,6], left = 2, right = 8
Output: 7
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`
- `0 <= left <= right <= 109`

## Hints

_No hints available._

## Similar Questions

- [统计中位数为 K 的子数组](https://leetcode.cn/problems/count-subarrays-with-median-k/) (Hard)
- [边界元素是最大值的子数组数目](https://leetcode.cn/problems/find-the-number-of-subarrays-where-boundary-elements-are-maximum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numSubarrayBoundedMax(vector<int>& nums, int left, int right) {
        
    }
};
```

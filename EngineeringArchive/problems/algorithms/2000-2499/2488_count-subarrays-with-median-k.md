---
id: "2488"
slug: "count-subarrays-with-median-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 51.513115109473226
likes: 203
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-median-k/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-median-k/"
---

# 2488. 统计中位数为 K 的子数组 / Count Subarrays With Median K

## 中文题目

给你一个长度为 `n` 的数组 `nums` ，该数组由从 `1` 到 `n` 的 **不同** 整数组成。另给你一个正整数 `k` 。

统计并返回 `nums` 中的 **中位数** 等于 `k` 的非空子数组的数目。

**注意：**

- 数组的中位数是按 **递增** 顺序排列后位于 **中间** 的那个元素，如果数组长度为偶数，则中位数是位于中间靠 **左** 的那个元素。

  - 例如，`[2,3,1,4]` 的中位数是 `2` ，`[8,4,3,5,1]` 的中位数是 `4` 。
- 子数组是数组中的一个连续部分。

**示例 1：**

```
输入：nums = [3,2,1,4,5], k = 4
输出：3
解释：中位数等于 4 的子数组有：[4]、[4,5] 和 [1,4,5] 。
```

**示例 2：**

```
输入：nums = [2,3,1], k = 3
输出：1
解释：[3] 是唯一一个中位数等于 3 的子数组。
```

**提示：**

- `n == nums.length`
- `1 <= n <= 105`
- `1 <= nums[i], k <= n`
- `nums` 中的整数互不相同

## English Statement

You are given an array `nums` of size `n` consisting of **distinct** integers from `1` to `n` and a positive integer `k`.

Return *the number of non-empty subarrays in* `nums` *that have a **median** equal to* `k`.

**Note**:

- The median of an array is the **middle** element after sorting the array in **ascending** order. If the array is of even length, the median is the **left** middle element.

  - For example, the median of `[2,3,1,4]` is `2`, and the median of `[8,4,3,5,1]` is `4`.
- A subarray is a contiguous part of an array.

**Example 1:**

```
Input: nums = [3,2,1,4,5], k = 4
Output: 3
Explanation: The subarrays that have a median equal to 4 are: [4], [4,5] and [1,4,5].
```

**Example 2:**

```
Input: nums = [2,3,1], k = 3
Output: 1
Explanation: [3] is the only subarray that has a median equal to 3.
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 105`
- `1 <= nums[i], k <= n`
- The integers in `nums` are distinct.

## Hints

- Consider changing the numbers that are strictly greater than k in the array to 1, the numbers that are strictly smaller than k to -1, and k to 0.
- After the change, what property does a subarray with median k have in the new array?
- An array with median k should have a sum equal to either 0 or 1 in the new array and should contain the element k. How do you count such subarrays?

## Similar Questions

- [区间子数组个数](https://leetcode.cn/problems/number-of-subarrays-with-bounded-maximum/) (Medium)
- [大小为 K 且平均值大于等于阈值的子数组数目](https://leetcode.cn/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/) (Medium)
- [所有子数组中不平衡数字之和](https://leetcode.cn/problems/sum-of-imbalance-numbers-of-all-subarrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSubarrays(vector<int>& nums, int k) {
        
    }
};
```

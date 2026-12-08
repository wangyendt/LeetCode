---
id: "2547"
slug: "minimum-cost-to-split-an-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming","counting"]
ac_rate: 63.12634635197153
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-split-an-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-split-an-array/"
---

# 2547. 拆分数组的最小代价 / Minimum Cost to Split an Array

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。

将数组拆分成一些非空子数组。拆分的 **代价** 是每个子数组中的 **重要性** 之和。

令 `trimmed(subarray)` 作为子数组的一个特征，其中所有仅出现一次的数字将会被移除。

- 例如，`trimmed([3,1,2,4,3,4]) = [3,4,3,4]` 。

子数组的 **重要性** 定义为 `k + trimmed(subarray).length` 。

- 例如，如果一个子数组是 `[1,2,3,3,3,4,4]` ，`trimmed([1,2,3,3,3,4,4]) = [3,3,3,4,4]` 。这个子数组的重要性就是 `k + 5` 。

找出并返回拆分 `nums` 的所有可行方案中的最小代价。

**子数组** 是数组的一个连续 **非空** 元素序列。

**示例 1：**

```
输入：nums = [1,2,1,2,1,3,3], k = 2
输出：8
解释：将 nums 拆分成两个子数组：[1,2], [1,2,1,3,3]
[1,2] 的重要性是 2 + (0) = 2 。
[1,2,1,3,3] 的重要性是 2 + (2 + 2) = 6 。
拆分的代价是 2 + 6 = 8 ，可以证明这是所有可行的拆分方案中的最小代价。
```

**示例 2：**

```
输入：nums = [1,2,1,2,1], k = 2
输出：6
解释：将 nums 拆分成两个子数组：[1,2], [1,2,1] 。
[1,2] 的重要性是 2 + (0) = 2 。
[1,2,1] 的重要性是 2 + (2) = 4 。
拆分的代价是 2 + 4 = 6 ，可以证明这是所有可行的拆分方案中的最小代价。
```

**示例 3：**

```
输入：nums = [1,2,1,2,1], k = 5
输出：10
解释：将 nums 拆分成一个子数组：[1,2,1,2,1].
[1,2,1,2,1] 的重要性是 5 + (3 + 2) = 10 。
拆分的代价是 10 ，可以证明这是所有可行的拆分方案中的最小代价。
```

**提示：**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] < nums.length`
- `1 <= k <= 109`

## English Statement

You are given an integer array `nums` and an integer `k`.

Split the array into some number of non-empty subarrays. The **cost** of a split is the sum of the **importance value** of each subarray in the split.

Let `trimmed(subarray)` be the version of the subarray where all numbers which appear only once are removed.

- For example, `trimmed([3,1,2,4,3,4]) = [3,4,3,4].`

The **importance value** of a subarray is `k + trimmed(subarray).length`.

- For example, if a subarray is `[1,2,3,3,3,4,4]`, then trimmed(`[1,2,3,3,3,4,4]) = [3,3,3,4,4].`The importance value of this subarray will be `k + 5`.

Return *the minimum possible cost of a split of* `nums`.

A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,2,1,2,1,3,3], k = 2
Output: 8
Explanation: We split nums to have two subarrays: [1,2], [1,2,1,3,3].
The importance value of [1,2] is 2 + (0) = 2.
The importance value of [1,2,1,3,3] is 2 + (2 + 2) = 6.
The cost of the split is 2 + 6 = 8. It can be shown that this is the minimum possible cost among all the possible splits.
```

**Example 2:**

```
Input: nums = [1,2,1,2,1], k = 2
Output: 6
Explanation: We split nums to have two subarrays: [1,2], [1,2,1].
The importance value of [1,2] is 2 + (0) = 2.
The importance value of [1,2,1] is 2 + (2) = 4.
The cost of the split is 2 + 4 = 6. It can be shown that this is the minimum possible cost among all the possible splits.
```

**Example 3:**

```
Input: nums = [1,2,1,2,1], k = 5
Output: 10
Explanation: We split nums to have one subarray: [1,2,1,2,1].
The importance value of [1,2,1,2,1] is 5 + (3 + 2) = 10.
The cost of the split is 10. It can be shown that this is the minimum possible cost among all the possible splits.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] < nums.length`
- `1 <= k <= 109`

## Hints

- Let's denote dp\[r\] = minimum cost to partition the first r elements of nums. What would be the transitions of such dynamic programming?
- dp\[r\] = min(dp\[l\] + importance(nums\[l..r\])) over all 0 <= l < r. This already gives us an O(n^3) approach, as importance can be calculated in linear time, and there are a total of O(n^2) transitions.
- Can you think of a way to compute multiple importance values of related subarrays faster?
- importance(nums\[l-1..r\]) is either importance(nums\[l..r\]) if a new unique element is added, importance(nums\[l..r\]) + 1 if an old element that appeared at least twice is added, or importance(nums\[l..r\]) + 2, if a previously unique element is duplicated. This allows us to compute importance(nums\[l..r\]) for all 0 <= l < r in O(n) by keeping a frequency table and decreasing l from r-1 down to 0.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [分割数组的最大值](https://leetcode.cn/problems/split-array-largest-sum/) (Hard)
- [将数组分成最小总代价的子数组 II](https://leetcode.cn/problems/divide-an-array-into-subarrays-with-minimum-cost-ii/) (Hard)
- [划分数组得到最小的值之和](https://leetcode.cn/problems/minimum-sum-of-values-by-dividing-array/) (Hard)
- [将数组分割为子数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-divide-array-into-subarrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<int>& nums, int k) {
        
    }
};
```

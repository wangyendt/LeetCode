---
id: "410"
slug: "split-array-largest-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search","dynamic-programming","prefix-sum"]
ac_rate: 60.96329211937089
likes: 1148
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-largest-sum/"
leetcode_com_url: "https://leetcode.com/problems/split-array-largest-sum/"
---

# 410. 分割数组的最大值 / Split Array Largest Sum

## 中文题目

给定一个非负整数数组 `nums` 和一个整数 `k` ，你需要将这个数组分成 `k` 个非空的连续子数组，使得这 `k` 个子数组各自和的最大值 **最小**。

返回分割后最小的和的最大值。

**子数组** 是数组中连续的部分。

**示例 1：**

```
输入：nums = [7,2,5,10,8], k = 2
输出：18
解释：
一共有四种方法将 nums 分割为 2 个子数组。 
其中最好的方式是将其分为 [7,2,5] 和 [10,8] 。
因为此时这两个子数组各自的和的最大值为18，在所有情况中最小。
```

**示例 2：**

```
输入：nums = [1,2,3,4,5], k = 2
输出：9
```

**示例 3：**

```
输入：nums = [1,4,4], k = 3
输出：4
```

**提示：**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 106`
- `1 <= k <= min(50, nums.length)`

## English Statement

Given an integer array `nums` and an integer `k`, split `nums` into `k` non-empty subarrays such that the largest sum of any subarray is **minimized**.

Return *the minimized largest sum of the split*.

A **subarray** is a contiguous part of the array.

**Example 1:**

```
Input: nums = [7,2,5,10,8], k = 2
Output: 18
Explanation: There are four ways to split nums into two subarrays.
The best way is to split it into [7,2,5] and [10,8], where the largest sum among the two subarrays is only 18.
```

**Example 2:**

```
Input: nums = [1,2,3,4,5], k = 2
Output: 9
Explanation: There are four ways to split nums into two subarrays.
The best way is to split it into [1,2,3] and [4,5], where the largest sum among the two subarrays is only 9.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 106`
- `1 <= k <= min(50, nums.length)`

## Hints

_No hints available._

## Similar Questions

- [在 D 天内送达包裹的能力](https://leetcode.cn/problems/capacity-to-ship-packages-within-d-days/) (Medium)
- [分享巧克力](https://leetcode.cn/problems/divide-chocolate/) (Hard)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)
- [长度为 K 的最大偶数和子序列](https://leetcode.cn/problems/subsequence-of-size-k-with-the-largest-even-sum/) (Medium)
- [花园的最大总美丽值](https://leetcode.cn/problems/maximum-total-beauty-of-the-gardens/) (Hard)
- [分割数组的方案数](https://leetcode.cn/problems/number-of-ways-to-split-array/) (Medium)
- [拆分数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-split-an-array/) (Hard)
- [将元素分配到两个数组中 I](https://leetcode.cn/problems/distribute-elements-into-two-arrays-i/) (Easy)
- [将元素分配到两个数组中 II](https://leetcode.cn/problems/distribute-elements-into-two-arrays-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int splitArray(vector<int>& nums, int k) {
        
    }
};
```

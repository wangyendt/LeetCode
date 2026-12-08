---
id: "53"
slug: "maximum-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","divide-and-conquer","dynamic-programming"]
ac_rate: 56.98291362726836
likes: 7537
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray/"
---

# 53. 最大子数组和 / Maximum Subarray

## 中文题目

给你一个整数数组 `nums` ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。

**子数组** 是数组中的一个连续部分。

**示例 1：**

```
输入：nums = [-2,1,-3,4,-1,2,1,-5,4]
输出：6
解释：连续子数组 [4,-1,2,1] 的和最大，为 6 。
```

**示例 2：**

```
输入：nums = [1]
输出：1
```

**示例 3：**

```
输入：nums = [5,4,-1,7,8]
输出：23
```

**提示：**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

**进阶：**如果你已经实现复杂度为 `O(n)` 的解法，尝试使用更为精妙的 **分治法** 求解。

## English Statement

Given an integer array `nums`, find the subarray with the largest sum, and return *its sum*.

**Example 1:**

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
```

**Example 2:**

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.
```

**Example 3:**

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

**Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Hints

_No hints available._

## Similar Questions

- [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) (Easy)
- [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) (Medium)
- [数组的度](https://leetcode.cn/problems/degree-of-an-array/) (Easy)
- [最长湍流子数组](https://leetcode.cn/problems/longest-turbulent-subarray/) (Medium)
- [拼接数组的最大分数](https://leetcode.cn/problems/maximum-score-of-spliced-array/) (Hard)
- [任意子数组和的绝对值的最大值](https://leetcode.cn/problems/maximum-absolute-sum-of-any-subarray/) (Medium)
- [经过一次操作后的最大子数组和](https://leetcode.cn/problems/maximum-subarray-sum-after-one-operation/) (Medium)
- [最大波动的子字符串](https://leetcode.cn/problems/substring-with-largest-variance/) (Hard)
- [统计得分小于 K 的子数组数目](https://leetcode.cn/problems/count-subarrays-with-score-less-than-k/) (Hard)
- [数组中字符串的最大值](https://leetcode.cn/problems/maximum-value-of-a-string-in-an-array/) (Easy)
- [找到最大开销的子字符串](https://leetcode.cn/problems/find-the-substring-with-maximum-cost/) (Medium)
- [K 件物品的最大和](https://leetcode.cn/problems/k-items-with-the-maximum-sum/) (Easy)
- [最大好子数组和](https://leetcode.cn/problems/maximum-good-subarray-sum/) (Medium)
- [删除所有值为某个元素后的最大子数组和](https://leetcode.cn/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        
    }
};
```

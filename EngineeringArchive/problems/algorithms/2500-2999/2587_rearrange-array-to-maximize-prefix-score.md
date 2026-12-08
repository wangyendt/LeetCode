---
id: "2587"
slug: "rearrange-array-to-maximize-prefix-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","prefix-sum","sorting"]
ac_rate: 45.04367891874073
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rearrange-array-to-maximize-prefix-score/"
leetcode_com_url: "https://leetcode.com/problems/rearrange-array-to-maximize-prefix-score/"
---

# 2587. 重排数组以得到最大前缀分数 / Rearrange Array to Maximize Prefix Score

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。你可以将 `nums` 中的元素按 **任意顺序** 重排（包括给定顺序）。

令 `prefix` 为一个数组，它包含了 `nums` 重新排列后的前缀和。换句话说，`prefix[i]` 是 `nums` 重新排列后下标从 `0` 到 `i` 的元素之和。`nums` 的 **分数** 是 `prefix` 数组中正整数的个数。

返回可以得到的最大分数。

**示例 1：**

```
输入：nums = [2,-1,0,1,-3,3,-3]
输出：6
解释：数组重排为 nums = [2,3,1,-1,-3,0,-3] 。
prefix = [2,5,6,5,2,2,-1] ，分数为 6 。
可以证明 6 是能够得到的最大分数。
```

**示例 2：**

```
输入：nums = [-2,-3,0]
输出：0
解释：不管怎么重排数组得到的分数都是 0 。
```

**提示：**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums`. You can rearrange the elements of `nums` to **any order** (including the given order).

Let `prefix` be the array containing the prefix sums of `nums` after rearranging it. In other words, `prefix[i]` is the sum of the elements from `0` to `i` in `nums` after rearranging it. The **score** of `nums` is the number of positive integers in the array `prefix`.

Return *the maximum score you can achieve*.

**Example 1:**

```
Input: nums = [2,-1,0,1,-3,3,-3]
Output: 6
Explanation: We can rearrange the array into nums = [2,3,1,-1,-3,0,-3].
prefix = [2,5,6,5,2,2,-1], so the score is 6.
It can be shown that 6 is the maximum score we can obtain.
```

**Example 2:**

```
Input: nums = [-2,-3,0]
Output: 0
Explanation: Any rearrangement of the array will result in a score of 0.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`

## Hints

- The best order of the array is in decreasing order.
- Sort the array in decreasing order and count the number of positive values in the prefix sum array.

## Similar Questions

- [两地调度](https://leetcode.cn/problems/two-city-scheduling/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(vector<int>& nums) {
        
    }
};
```

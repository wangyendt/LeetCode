---
id: "2439"
slug: "minimize-maximum-of-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","dynamic-programming","prefix-sum"]
ac_rate: 47.144384550273976
likes: 124
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-maximum-of-array/"
leetcode_com_url: "https://leetcode.com/problems/minimize-maximum-of-array/"
---

# 2439. 最小化数组中的最大值 / Minimize Maximum of Array

## 中文题目

给你一个下标从 **0** 开始的数组 `nums` ，它含有 `n` 个非负整数。

每一步操作中，你需要：

- 选择一个满足 `1 <= i < n` 的整数 `i` ，且 `nums[i] > 0` 。
- 将 `nums[i]` 减 1 。
- 将 `nums[i - 1]` 加 1 。

你可以对数组执行 **任意** 次上述操作，请你返回可以得到的 `nums` 数组中 **最大值** **最小** 为多少。

**示例 1：**

```
输入：nums = [3,7,1,6]
输出：5
解释：
一串最优操作是：
1. 选择 i = 1 ，nums 变为 [4,6,1,6] 。
2. 选择 i = 3 ，nums 变为 [4,6,2,5] 。
3. 选择 i = 1 ，nums 变为 [5,5,2,5] 。
nums 中最大值为 5 。无法得到比 5 更小的最大值。
所以我们返回 5 。
```

**示例 2：**

```
输入：nums = [10,1]
输出：10
解释：
最优解是不改动 nums ，10 是最大值，所以返回 10 。
```

**提示：**

- `n == nums.length`
- `2 <= n <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** array `nums` comprising of `n` non-negative integers.

In one operation, you must:

- Choose an integer `i` such that `1 <= i < n` and `nums[i] > 0`.
- Decrease `nums[i]` by 1.
- Increase `nums[i - 1]` by 1.

Return *the **minimum** possible value of the **maximum** integer of* `nums` *after performing **any** number of operations*.

**Example 1:**

```
Input: nums = [3,7,1,6]
Output: 5
Explanation:
One set of optimal operations is as follows:
1. Choose i = 1, and nums becomes [4,6,1,6].
2. Choose i = 3, and nums becomes [4,6,2,5].
3. Choose i = 1, and nums becomes [5,5,2,5].
The maximum integer of nums is 5. It can be shown that the maximum number cannot be less than 5.
Therefore, we return 5.
```

**Example 2:**

```
Input: nums = [10,1]
Output: 10
Explanation:
It is optimal to leave nums as is, and since 10 is the maximum value, we return 10.
```

**Constraints:**

- `n == nums.length`
- `2 <= n <= 105`
- `0 <= nums[i] <= 109`

## Hints

- Try a binary search approach.
- Perform a binary search over the minimum value that can be achieved for the maximum number of the array.
- In each binary search iteration, iterate through the array backwards, greedily decreasing the current element until it is within the limit.

## Similar Questions

- [每个小孩最多能分到多少糖果](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/) (Medium)
- [准时到达的列车最小时速](https://leetcode.cn/problems/minimum-speed-to-arrive-on-time/) (Medium)
- [完成旅途的最少时间](https://leetcode.cn/problems/minimum-time-to-complete-trips/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeArrayValue(vector<int>& nums) {
        
    }
};
```

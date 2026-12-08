---
id: "1959"
slug: "minimum-total-space-wasted-with-k-resizing-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 52.459600760456276
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-total-space-wasted-with-k-resizing-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-total-space-wasted-with-k-resizing-operations/"
---

# 1959. K 次调整数组大小浪费的最小总空间 / Minimum Total Space Wasted With K Resizing Operations

## 中文题目

你正在设计一个动态数组。给你一个下标从 **0** 开始的整数数组 `nums` ，其中 `nums[i]` 是 `i` 时刻数组中的元素数目。除此以外，你还有一个整数 `k` ，表示你可以 **调整** 数组大小的 **最多** 次数（每次都可以调整成 **任意** 大小）。

`t` 时刻数组的大小 `sizet` 必须大于等于 `nums[t]` ，因为数组需要有足够的空间容纳所有元素。`t` 时刻 **浪费的空间** 为 `sizet - nums[t]` ，**总** 浪费空间为满足 `0 <= t < nums.length` 的每一个时刻 `t` 浪费的空间 **之和** 。

在调整数组大小不超过 `k` 次的前提下，请你返回 **最小总浪费空间** 。

**注意：**数组最开始时可以为 **任意大小** ，且 **不计入** 调整大小的操作次数。

**示例 1：**

```
输入：nums = [10,20], k = 0
输出：10
解释：size = [20,20].
我们可以让数组初始大小为 20 。
总浪费空间为 (20 - 10) + (20 - 20) = 10 。
```

**示例 2：**

```
输入：nums = [10,20,30], k = 1
输出：10
解释：size = [20,20,30].
我们可以让数组初始大小为 20 ，然后时刻 2 调整大小为 30 。
总浪费空间为 (20 - 10) + (20 - 20) + (30 - 30) = 10 。
```

**示例 3：**

```
输入：nums = [10,20,15,30,20], k = 2
输出：15
解释：size = [10,20,20,30,30].
我们可以让数组初始大小为 10 ，时刻 1 调整大小为 20 ，时刻 3 调整大小为 30 。
总浪费空间为 (10 - 10) + (20 - 20) + (20 - 15) + (30 - 30) + (30 - 20) = 15 。
```

**提示：**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 106`
- `0 <= k <= nums.length - 1`

## English Statement

You are currently designing a dynamic array. You are given a **0-indexed** integer array `nums`, where `nums[i]` is the number of elements that will be in the array at time `i`. In addition, you are given an integer `k`, the **maximum** number of times you can **resize** the array (to **any** size).

The size of the array at time `t`, `sizet`, must be at least `nums[t]` because there needs to be enough space in the array to hold all the elements. The **space wasted** at time `t` is defined as `sizet - nums[t]`, and the **total** space wasted is the **sum** of the space wasted across every time `t` where `0 <= t < nums.length`.

Return *the **minimum** **total space wasted** if you can resize the array at most* `k` *times*.

**Note:** The array can have **any size** at the start and does **not** count towards the number of resizing operations.

**Example 1:**

```
Input: nums = [10,20], k = 0
Output: 10
Explanation: size = [20,20].
We can set the initial size to be 20.
The total wasted space is (20 - 10) + (20 - 20) = 10.
```

**Example 2:**

```
Input: nums = [10,20,30], k = 1
Output: 10
Explanation: size = [20,20,30].
We can set the initial size to be 20 and resize to 30 at time 2. 
The total wasted space is (20 - 10) + (20 - 20) + (30 - 30) = 10.
```

**Example 3:**

```
Input: nums = [10,20,15,30,20], k = 2
Output: 15
Explanation: size = [10,20,20,30,30].
We can set the initial size to 10, resize to 20 at time 1, and resize to 30 at time 3.
The total wasted space is (10 - 10) + (20 - 20) + (20 - 15) + (30 - 30) + (30 - 20) = 15.
```

**Constraints:**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 106`
- `0 <= k <= nums.length - 1`

## Hints

- Given a range, how can you find the minimum waste if you can't perform any resize operations?
- Can we build our solution using dynamic programming using the current index and the number of resizing operations performed as the states?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSpaceWastedKResizing(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSpaceWastedKResizing(vector<int>& nums, int k) {
        
    }
};
```

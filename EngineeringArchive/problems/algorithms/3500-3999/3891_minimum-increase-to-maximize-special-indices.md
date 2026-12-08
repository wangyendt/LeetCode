---
id: "3891"
slug: "minimum-increase-to-maximize-special-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming","prefix-sum"]
ac_rate: 31.932367149758456
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-increase-to-maximize-special-indices/"
leetcode_com_url: "https://leetcode.com/problems/minimum-increase-to-maximize-special-indices/"
---

# 3891. 最大化特殊下标数目的最少增加次数 / Minimum Increase to Maximize Special Indices

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

如果 `nums[i] > nums[i - 1]` 且 `nums[i] > nums[i + 1]`，则下标 `i` (`0 < i < n - 1`) 是 **特殊的** 。

你可以执行操作，选择 **任意** 下标 `i` 并将 `nums[i]` **增加** 1。

你的目标是：

- **最大化** **特殊** 下标的数量。
- **最小化** 达到该 **最大值** 所需的总 **操作** 数。

返回所需的 **最小** 总操作数。

**示例 1：**

**输入：** nums = \[1,2,2\]

**输出：** 1

**解释：**

- 从 `nums = [1, 2, 2]` 开始。
- 将 `nums[1]` 增加 1，数组变为 `[1, 3, 2]`。
- 最终数组是 `[1, 3, 2]`，有 1 个特殊的下标，这是可达到的最大值。
- 不可能用更少的操作达到这个数量的特殊的下标。因此，答案是 1。

**示例 2：**

**输入：** nums = \[2,1,1,3\]

**输出：** 2

**解释：**

- 从 `nums = [2, 1, 1, 3]` 开始。
- 在下标 1 处执行 2 次操作，数组变为 `[2, 3, 1, 3]`。
- 最终数组是 `[2, 3, 1, 3]`，有 1 个特殊的下标，这是可达到的最大值。因此，答案是 2。

**示例 3：**

**输入：** nums = \[5,2,1,4,3\]

**输出：** 4

**解释：**​​​​​​​​​​​​​​

- 从 `nums = [5, 2, 1, 4, 3]` 开始。
- 在下标 1 处执行 4 次操作，数组变为 `[5, 6, 1, 4, 3]`。
- 最终数组是 `[5, 6, 1, 4, 3]`，有 2 个特殊的下标，这是可达到的最大值。因此，答案是 4。​​​​​​​

**提示：**

- `3 <= n <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

An index `i` (`0 < i < n - 1`) is **special** if `nums[i] > nums[i - 1]` and `nums[i] > nums[i + 1]`.

You may perform operations where you choose **any** index `i` and **increase** `nums[i]` by 1.

Your goal is to:

- **Maximize** the number of **special** indices.
- **Minimize** the total number of **operations** required to achieve that **maximum**.

Return an integer denoting the **minimum** total number of operations required.

**Example 1:**

**Input:** nums = \[1,2,2\]

**Output:** 1

**Explanation:**​​​​​​​

- Start with `nums = [1, 2, 2]`.
- Increase `nums[1]` by 1, array becomes `[1, 3, 2]`.
- The final array is `[1, 3, 2]` has 1 special index, which is the maximum achievable.
- It is impossible to achieve this number of special indices with fewer operations. Thus, the answer is 1.

**Example 2:**

**Input:** nums = \[2,1,1,3\]

**Output:** 2

**Explanation:**​​​​​​​

- Start with `nums = [2, 1, 1, 3]`.
- Perform 2 operations at index 1, array becomes `[2, 3, 1, 3]`.
- The final array is `[2, 3, 1, 3]` has 1 special index, which is the maximum achievable. Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[5,2,1,4,3\]

**Output:** 4

**Explanation:**​​​​​​​​​​​​​​​​​​​​​

- Start with `nums = [5, 2, 1, 4, 3]`.
- Perform 4 operations at index 1, array becomes `[5, 6, 1, 4, 3]`.
- The final array is `[5, 6, 1, 4, 3]` has 2 special indices, which is the maximum achievable. Thus, the answer is 4.​​​​​​​

**Constraints:**

- `3 <= n <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Use dynamic programming.
- Let `dp[i] = (max_i, min_i)`, where `max_i` is the maximum number of special indices you can make using the first `i` elements, and `min_i` is the minimum number of operations needed to achieve that.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minIncrease(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minIncrease(vector<int>& nums) {
        
    }
};
```

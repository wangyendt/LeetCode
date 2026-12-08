---
id: "3695"
slug: "maximize-alternating-sum-using-swaps"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","union-find","array","sorting"]
ac_rate: 72.18498659517427
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-alternating-sum-using-swaps/"
leetcode_com_url: "https://leetcode.com/problems/maximize-alternating-sum-using-swaps/"
---

# 3695. 交换元素后的最大交替和 / Maximize Alternating Sum Using Swaps

## 中文题目

给你一个整数数组 `nums`。

你希望最大化 `nums` 的 **交替和**：将偶数下标的元素 **相加** 并 **减去** 奇数索引的元素获得的值。即 `nums[0] - nums[1] + nums[2] - nums[3]...`

同时给你一个二维整数数组 `swaps`，其中 `swaps[i] = [pi, qi]`。对于 `swaps` 中的每对 `[pi, qi]`，你可以交换索引 `pi` 和 `qi` 处的元素。这些交换可以进行任意次数和任意顺序。

返回 `nums` 可能的最大 **交替和**。

****示例 1:****

**输入：**nums = \[1,2,3\], swaps = \[\[0,2\],\[1,2\]\]

**输出：**4

**解释：**

当 `nums` 为 `[2, 1, 3]` 或 `[3, 1, 2]` 时，可以实现最大交替和。例如，你可以通过以下方式得到 `nums = [2, 1, 3]`。

- 交换 `nums[0]` 和 `nums[2]`。此时 `nums` 为 `[3, 2, 1]`。
- 交换 `nums[1]` 和 `nums[2]`。此时 `nums` 为 `[3, 1, 2]`。
- 交换 `nums[0]` 和 `nums[2]`。此时 `nums` 为 `[2, 1, 3]`。

****示例 2:****

**输入：**nums = \[1,2,3\], swaps = \[\[1,2\]\]

**输出：**2

**解释：**

不进行任何交换即可实现最大交替和。

****示例 3:****

**输入：**nums = \[1,1000000000,1,1000000000,1,1000000000\], swaps = \[\]

**输出：**-2999999997

**解释：**

由于我们不能进行任何交换，因此不进行任何交换即可实现最大交替和。

**提示:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= swaps.length <= 105`
- `swaps[i] = [pi, qi]`
- `0 <= pi < qi <= nums.length - 1`
- `[pi, qi] != [pj, qj]`

## English Statement

You are given an integer array `nums`.

You want to maximize the **alternating sum** of `nums`, which is defined as the value obtained by **adding** elements at even indices and **subtracting** elements at odd indices. That is, `nums[0] - nums[1] + nums[2] - nums[3]...`

You are also given a 2D integer array `swaps` where `swaps[i] = [pi, qi]`. For each pair `[pi, qi]` in `swaps`, you are allowed to swap the elements at indices `pi` and `qi`. These swaps can be performed any number of times and in any order.

Return the maximum possible **alternating sum** of `nums`.

**Example 1:**

**Input:** nums = \[1,2,3\], swaps = \[\[0,2\],\[1,2\]\]

**Output:** 4

**Explanation:**

The maximum alternating sum is achieved when `nums` is `[2, 1, 3]` or `[3, 1, 2]`. As an example, you can obtain `nums = [2, 1, 3]` as follows.

- Swap `nums[0]` and `nums[2]`. `nums` is now `[3, 2, 1]`.
- Swap `nums[1]` and `nums[2]`. `nums` is now `[3, 1, 2]`.
- Swap `nums[0]` and `nums[2]`. `nums` is now `[2, 1, 3]`.

**Example 2:**

**Input:** nums = \[1,2,3\], swaps = \[\[1,2\]\]

**Output:** 2

**Explanation:**

The maximum alternating sum is achieved by not performing any swaps.

**Example 3:**

**Input:** nums = \[1,1000000000,1,1000000000,1,1000000000\], swaps = \[\]

**Output:** -2999999997

**Explanation:**

Since we cannot perform any swaps, the maximum alternating sum is achieved by not performing any swaps.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= swaps.length <= 105`
- `swaps[i] = [pi, qi]`
- `0 <= pi < qi <= nums.length - 1`
- `[pi, qi] != [pj, qj]`

## Hints

- Build connected components using a DSU (disjoint-set union).
- Let `E` be the count of even indices inside that component. In each component, place the largest `E` values on the component's even indices.
- The component's contribution to the alternating sum is `2 * sumTopE - sumAll`, where `sumTopE` is the sum of the largest `E` values and `sumAll` is the sum of all values in the component.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAlternatingSum(self, nums: List[int], swaps: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxAlternatingSum(vector<int>& nums, vector<vector<int>>& swaps) {
        
    }
};
```

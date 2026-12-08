---
id: "3139"
slug: "minimum-cost-to-equalize-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","enumeration"]
ac_rate: 22.895301693298354
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-equalize-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-equalize-array/"
---

# 3139. 使数组中所有元素相等的最小开销 / Minimum Cost to Equalize Array

## 中文题目

给你一个整数数组 `nums` 和两个整数 `cost1` 和 `cost2` 。你可以执行以下 **任一** 操作 **任意** 次：

- 从 `nums` 中选择下标 `i` 并且将 `nums[i]` **增加** `1` ，开销为 `cost1`。
- 选择 `nums` 中两个 **不同** 下标 `i` 和 `j` ，并且将 `nums[i]` 和 `nums[j]` 都 **增加** `1` ，开销为 `cost2` 。

你的目标是使数组中所有元素都 **相等** ，请你返回需要的 **最小开销** 之和。

由于答案可能会很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**nums = \[4,1\], cost1 = 5, cost2 = 2

**输出：**15

**解释：**

执行以下操作可以使数组中所有元素相等：

- 将 `nums[1]` 增加 1 ，开销为 5 ，`nums` 变为 `[4,2]` 。
- 将 `nums[1]` 增加 1 ，开销为 5 ，`nums` 变为 `[4,3]` 。
- 将 `nums[1]` 增加 1 ，开销为 5 ，`nums` 变为 `[4,4]` 。

总开销为 15 。

**示例 2：**

**输入：**nums = \[2,3,3,3,5\], cost1 = 2, cost2 = 1

**输出：**6

**解释：**

执行以下操作可以使数组中所有元素相等：

- 将 `nums[0]` 和 `nums[1]` 同时增加 1 ，开销为 1 ，`nums` 变为 `[3,4,3,3,5]` 。
- 将 `nums[0]` 和 `nums[2]` 同时增加 1 ，开销为 1 ，`nums` 变为 `[4,4,4,3,5]` 。
- 将 `nums[0]` 和 `nums[3]` 同时增加 1 ，开销为 1 ，`nums` 变为 `[5,4,4,4,5]` 。
- 将 `nums[1]` 和 `nums[2]` 同时增加 1 ，开销为 1 ，`nums` 变为 `[5,5,5,4,5]` 。
- 将 `nums[3]` 增加 1 ，开销为 2 ，`nums` 变为 `[5,5,5,5,5]` 。

总开销为 6 。

**示例 3：**

**输入：**nums = \[3,5,3\], cost1 = 1, cost2 = 3

**输出：**4

**解释：**

执行以下操作可以使数组中所有元素相等：

- 将 `nums[0]` 增加 1 ，开销为 1 ，`nums` 变为 `[4,5,3]` 。
- 将 `nums[0]` 增加 1 ，开销为 1 ，`nums` 变为 `[5,5,3]` 。
- 将 `nums[2]` 增加 1 ，开销为 1 ，`nums` 变为 `[5,5,4]` 。
- 将 `nums[2]` 增加 1 ，开销为 1 ，`nums` 变为 `[5,5,5]` 。

总开销为 4 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= cost1 <= 106`
- `1 <= cost2 <= 106`

## English Statement

You are given an integer array `nums` and two integers `cost1` and `cost2`. You are allowed to perform **either** of the following operations **any** number of times:

- Choose an index `i` from `nums` and **increase** `nums[i]` by `1` for a cost of `cost1`.
- Choose two **different** indices `i`, `j`, from `nums` and **increase** `nums[i]` and `nums[j]` by `1` for a cost of `cost2`.

Return the **minimum** **cost** required to make all elements in the array **equal***.*

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[4,1\], cost1 = 5, cost2 = 2

**Output:** 15

**Explanation:**

The following operations can be performed to make the values equal:

- Increase `nums[1]` by 1 for a cost of 5. `nums` becomes `[4,2]`.
- Increase `nums[1]` by 1 for a cost of 5. `nums` becomes `[4,3]`.
- Increase `nums[1]` by 1 for a cost of 5. `nums` becomes `[4,4]`.

The total cost is 15.

**Example 2:**

**Input:** nums = \[2,3,3,3,5\], cost1 = 2, cost2 = 1

**Output:** 6

**Explanation:**

The following operations can be performed to make the values equal:

- Increase `nums[0]` and `nums[1]` by 1 for a cost of 1. `nums` becomes `[3,4,3,3,5]`.
- Increase `nums[0]` and `nums[2]` by 1 for a cost of 1. `nums` becomes `[4,4,4,3,5]`.
- Increase `nums[0]` and `nums[3]` by 1 for a cost of 1. `nums` becomes `[5,4,4,4,5]`.
- Increase `nums[1]` and `nums[2]` by 1 for a cost of 1. `nums` becomes `[5,5,5,4,5]`.
- Increase `nums[3]` by 1 for a cost of 2. `nums` becomes `[5,5,5,5,5]`.

The total cost is 6.

**Example 3:**

**Input:** nums = \[3,5,3\], cost1 = 1, cost2 = 3

**Output:** 4

**Explanation:**

The following operations can be performed to make the values equal:

- Increase `nums[0]` by 1 for a cost of 1. `nums` becomes `[4,5,3]`.
- Increase `nums[0]` by 1 for a cost of 1. `nums` becomes `[5,5,3]`.
- Increase `nums[2]` by 1 for a cost of 1. `nums` becomes `[5,5,4]`.
- Increase `nums[2]` by 1 for a cost of 1. `nums` becomes `[5,5,5]`.

The total cost is 4.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= cost1 <= 106`
- `1 <= cost2 <= 106`

## Hints

- How can you determine the minimum cost if you know the maximum value in the array once all values are made equal?
- If `cost2 > cost1 * 2`, we should just use `cost1` to change all the values to the maximum one.
- Otherwise, it's optimal to choose the smallest two values and use `cost2` to increase both of them.
- Since the maximum value is known, calculate the required increases to equalize all values, instead of naively simulating the operations.
- There are not a lot of candidates for the maximum; we can try all of them and choose which uses the minimum number of operations.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCostToEqualizeArray(self, nums: List[int], cost1: int, cost2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCostToEqualizeArray(vector<int>& nums, int cost1, int cost2) {
        
    }
};
```

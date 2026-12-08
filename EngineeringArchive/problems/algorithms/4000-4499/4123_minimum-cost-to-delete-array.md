---
id: "4123"
slug: "minimum-cost-to-delete-array"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 56.7489114658926
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-delete-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-delete-array/"
---

# 4123. 删除数组的最小代价 / Minimum Cost to Delete Array

## 中文题目

给你一个整数数组 `nums`。

每次操作，你可以从当前数组中任选一个长度 **至少为 2** 的 **子数组**，并将其删除。该操作的代价为所选子数组的 **首尾** 元素之和。

每次操作后，将剩余元素按原有顺序拼接起来。

返回删除 **整个** 数组所需的 **最小** 总代价。

**子数组** 是数组中一段连续且 **非空** 的元素序列。

**示例 1：**

**输入：** nums = \[2,-7,3,-5\]

**输出：** -7

**解释：**

- 删除 `[-7, 3]`，代价为 `-7 + 3 = -4`。数组变为 `[2, -5]`。
- 删除 `[2, -5]`，代价为 `2 + (-5) = -3`。
- 总代价为 `-4 + (-3) = -7`。

**示例 2：**

**输入：** nums = \[4,0,-5,2\]

**输出：** 1

**解释：**

- 删除 `[0, -5]`，代价为 `0 + (-5) = -5`。数组变为 `[4, 2]`。
- 删除 `[4, 2]`，代价为 `4 + 2 = 6`。
- 总代价为 `-5 + 6 = 1`。

**示例 3：**

**输入：** nums = \[7,-8,1\]

**输出：** 8

**解释：**

- 要删除整个数组，必须在一次操作中删除全部三个元素。如果只删除两个元素，剩下的一个元素将无法删除。
- 删除 `[7, -8, 1]` 的代价为 `7 + 1 = 8`。

**提示：**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

In one operation, choose any **subarray** of the current array with length **at least two** and delete it. The cost of this operation is the sum of the **first and last** elements of the chosen subarray.

After each operation, the remaining elements are concatenated in their original order.

Return the **minimum** total cost required to delete the **entire** array.

**Example 1:**

**Input:** nums = \[2,-7,3,-5\]

**Output:** -7

**Explanation:**

- Delete `[-7, 3]` with cost `-7 + 3 = -4`. The array becomes `[2, -5]`.
- Delete `[2, -5]` with cost `2 + (-5) = -3`.
- The total cost is `-4 + (-3) = -7`.

**Example 2:**

**Input:** nums = \[4,0,-5,2\]

**Output:** 1

**Explanation:**

- Delete `[0, -5]` with cost `0 + (-5) = -5`. The array becomes `[4, 2]`.
- Delete `[4, 2]` with cost `4 + 2 = 6`.
- The total cost is `-5 + 6 = 1`.

**Example 3:**

**Input:** nums = \[7,-8,1\]

**Output:** 8

**Explanation:**

- To delete the entire array, all three elements must be deleted in one operation. Deleting only two elements would leave one element, which cannot be deleted.
- Deleting `[7, -8, 1]` costs `7 + 1 = 8`.

**Constraints:**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- Only the two endpoints of each deleted subarray contribute to the cost. Each element can contribute at most once.
- The original first and last elements must both contribute. Every operation contributes exactly two distinct elements, so an even number of interior elements must also contribute.
- Conversely, any even-sized selection of interior elements is achievable: pair them consecutively in their original order, delete each interval between a pair, then delete the remaining array using the original first and last elements.
- The problem therefore reduces to choosing an even number of interior elements with minimum sum. Maintain the minimum selected sum for each parity while scanning the interior.
- Initialize `even = 0` and `odd = infinity`. For each interior value `x`, simultaneously update `newEven = min(even, odd + x)` and `newOdd = min(odd, even + x)`. The answer is `nums[0] + nums[n - 1] + even`. Use 64-bit arithmetic.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(vector<int>& nums) {
        
    }
};
```

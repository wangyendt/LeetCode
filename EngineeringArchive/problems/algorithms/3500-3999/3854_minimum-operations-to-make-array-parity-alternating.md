---
id: "3854"
slug: "minimum-operations-to-make-array-parity-alternating"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 34.1280471470667
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-parity-alternating/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-parity-alternating/"
---

# 3854. 使数组奇偶交替的最少操作 / Minimum Operations to Make Array Parity Alternating

## 中文题目

给你一个整数数组 `nums`。

如果对于每一个下标 `i`（其中 `0 <= i < n - 1`），`nums[i]` 和 `nums[i + 1]` 具有不同的奇偶性（一个是偶数，另一个是奇数），则该数组被称为 **奇偶交替** 的。

在一次操作中，你可以选择任意下标 `i`，并将 `nums[i]` 增加 1 或减少 1。

返回一个长度为 2 的整数数组 `answer`，其中：

- `answer[0]` 是使数组变为奇偶交替所需的 **最少** 操作次数。
- `answer[1]` 是在所有通过执行 **恰好** `answer[0]` 次操作获得的奇偶交替数组中，`max(nums) - min(nums)` 的 **最小** 可能值。

长度为 1 的数组被认为是奇偶交替的。

**示例 1：**

**输入：** nums = \[-2,-3,1,4\]

**输出：** \[2,6\]

**解释：**

执行以下操作：

- 将 `nums[2]` 增加 1，得到 `nums = [-2, -3, 2, 4]`。
- 将 `nums[3]` 减少 1，得到 `nums = [-2, -3, 2, 3]`。

得到的数组是奇偶交替的，且 `max(nums) - min(nums) = 3 - (-3) = 6` 是所有使用恰好 2 次操作可获得的奇偶交替数组中的最小值。

**示例 2：**

**输入：** nums = \[0,2,-2\]

**输出：** \[1,3\]

**解释：**

执行以下操作：

- 将 `nums[1]` 减少 1，得到 `nums = [0, 1, -2]`。

得到的数组是奇偶交替的，且 `max(nums) - min(nums) = 1 - (-2) = 3` 是所有使用恰好 1 次操作可获得的奇偶交替数组中的最小值。

**示例 3：**

**输入：** nums = \[7\]

**输出：** \[0,0\]

**解释：**

不需要任何操作。数组已经是奇偶交替的，且 `max(nums) - min(nums) = 7 - 7 = 0`，这是可能的最小值。

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

An array is called **parity alternating** if for every index `i` where `0 <= i < n - 1`, `nums[i]` and `nums[i + 1]` have different parity (one is even and the other is odd).

In one operation, you may choose any index `i` and either increase `nums[i]` by 1 or decrease `nums[i]` by 1.

Return an integer array `answer` of length 2 where:

- `answer[0]` is the **minimum** number of operations required to make the array parity alternating.
- `answer[1]` is the **minimum** possible value of `max(nums) - min(nums)` taken over all arrays that are parity alternating and can be obtained by performing **exactly** `answer[0]` operations.

An array of length 1 is considered parity alternating.

**Example 1:**

**Input:** nums = \[-2,-3,1,4\]

**Output:** \[2,6\]

**Explanation:**

Applying the following operations:

- Increase `nums[2]` by 1, resulting in `nums = [-2, -3, 2, 4]`.
- Decrease `nums[3]` by 1, resulting in `nums = [-2, -3, 2, 3]`.

The resulting array is parity alternating, and the value of `max(nums) - min(nums) = 3 - (-3) = 6` is the minimum possible among all parity alternating arrays obtainable using exactly 2 operations.

**Example 2:**

**Input:** nums = \[0,2,-2\]

**Output:** \[1,3\]

**Explanation:**

Applying the following operation:

- Decrease `nums[1]` by 1, resulting in `nums = [0, 1, -2]`.

The resulting array is parity alternating, and the value of `max(nums) - min(nums) = 1 - (-2) = 3` is the minimum possible among all parity alternating arrays obtainable using exactly 1 operation.

**Example 3:**

**Input:** nums = \[7\]

**Output:** \[0,0\]

**Explanation:**

No operations are required. The array is already parity alternating, and the value of `max(nums) - min(nums) = 7 - 7 = 0`, which is the minimum possible.

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- A parity alternating array must follow one of two patterns: `even, odd, even, ...` or `odd, even, odd, ...`.
- If a position has the wrong parity, its value must be changed by exactly `+/-1` (one operation) to fix the parity.
- For each pattern, count the minimum operations needed to make all positions match the required parity.
- Among patterns with minimum operations, choose adjustments that minimize `max(nums) - min(nums)` while preserving parity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> makeParityAlternating(vector<int>& nums) {
        
    }
};
```

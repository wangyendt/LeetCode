---
id: "3785"
slug: "minimum-swaps-to-avoid-forbidden-values"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting"]
ac_rate: 35.64007057439718
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-swaps-to-avoid-forbidden-values/"
leetcode_com_url: "https://leetcode.com/problems/minimum-swaps-to-avoid-forbidden-values/"
---

# 3785. 避免禁用值的最小交换次数 / Minimum Swaps to Avoid Forbidden Values

## 中文题目

给你两个长度为 `n` 的整数数组 `nums` 和 `forbidden`。

你可以执行以下操作任意次（包括零次）：

- 选择两个 **不同** 下标 `i` 和 `j`，然后交换 `nums[i]` 和 `nums[j]`。

返回使得对于每个下标 `i`，`nums[i]` **不等于** `forbidden[i]` 所需的 **最小** 交换次数。如果无论如何都无法满足条件，返回 -1。

**示例 1：**

**输入：** nums = \[1,2,3\], forbidden = \[3,2,1\]

**输出：** 1

**解释：**

一种最优的交换方案：

- 选择 `nums` 中下标 `i = 0` 和 `j = 1`，交换它们，得到 `nums = [2, 1, 3]`。
- 交换完成后，对于每个下标 `i`，`nums[i]` 都不等于 `forbidden[i]`。

**示例 2：**

**输入：** nums = \[4,6,6,5\], forbidden = \[4,6,5,5\]

**输出：** 2

**解释：**

一种最优的交换方案：

- 选择 `nums` 中下标 `i = 0` 和 `j = 2`，交换它们，得到 `nums = [6, 6, 4, 5]`。
- 选择 `nums` 中下标 `i = 1` 和 `j = 3`，交换它们，得到 `nums = [6, 5, 4, 6]`。
- 交换完成后，对于每个下标 `i`，`nums[i]` 都不等于 `forbidden[i]`。

**示例 3：**

**输入：** nums = \[7,7\], forbidden = \[8,7\]

**输出：** -1

**解释：**

无法通过任何交换使得 `nums[i]` 对于所有下标 `i` 都不等于 `forbidden[i]`。

**示例 4：**

**输入：** nums = \[1,2\], forbidden = \[2,1\]

**输出：** 0

**解释：**

无需交换，因为对于每个下标 `i`，`nums[i]` 已经不等于 `forbidden[i]`，因此答案是 0。

**提示：**

- `1 <= n == nums.length == forbidden.length <= 105`
- `1 <= nums[i], forbidden[i] <= 109`

## English Statement

You are given two integer arrays, `nums` and `forbidden`, each of length `n`.

You may perform the following operation any number of times (including zero):

- Choose two **distinct** indices `i` and `j`, and swap `nums[i]` with `nums[j]`.

Return the **minimum** number of swaps required such that, for every index `i`, the value of `nums[i]` is **not equal** to `forbidden[i]`. If no amount of swaps can ensure that every index avoids its forbidden value, return -1.

**Example 1:**

**Input:** nums = \[1,2,3\], forbidden = \[3,2,1\]

**Output:** 1

**Explanation:**

One optimal set of swaps:

- Select indices `i = 0` and `j = 1` in `nums` and swap them, resulting in `nums = [2, 1, 3]`.
- After this swap, for every index `i`, `nums[i]` is not equal to `forbidden[i]`.

**Example 2:**

**Input:** nums = \[4,6,6,5\], forbidden = \[4,6,5,5\]

**Output:** 2

**Explanation:**

One optimal set of swaps:

- Select indices `i = 0` and `j = 2` in `nums` and swap them, resulting in `nums = [6, 6, 4, 5]`.
- Select indices `i = 1` and `j = 3` in `nums` and swap them, resulting in `nums = [6, 5, 4, 6]`.
- After these swaps, for every index `i`, `nums[i]` is not equal to `forbidden[i]`.

**Example 3:**

**Input:** nums = \[7,7\], forbidden = \[8,7\]

**Output:** -1

**Explanation:**

It is not possible to make `nums[i]` different from `forbidden[i]` for all indices.

**Example 4:**

**Input:** nums = \[1,2\], forbidden = \[2,1\]

**Output:** 0

**Explanation:**

No swaps are required because `nums[i]` is already different from `forbidden[i]` for all indices, so the answer is 0.

**Constraints:**

- `1 <= n == nums.length == forbidden.length <= 105`
- `1 <= nums[i], forbidden[i] <= 109`

## Hints

- Solve the problem greedily.
- Count combined frequencies of values in `nums` and `forbidden` into a map `freq`.
- If any `freq[val] >= n + 1` return `-1` (impossible).
- Collect bad positions (`nums[i] == forbidden[i]`) into a map `badPairs[val]` counts.
- Let `badPairsSum` be the sum of all bad counts and `maxBadPairs` the maximum bad count for any single value.
- The minimum swaps equals `max((badPairsSum + 1) / 2, maxBadPairs)` (i.e. ceil(badPairsSum/2) vs the largest same-value bad cluster).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSwaps(self, nums: List[int], forbidden: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSwaps(vector<int>& nums, vector<int>& forbidden) {
        
    }
};
```

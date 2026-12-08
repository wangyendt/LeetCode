---
id: "3987"
slug: "minimum-total-cost-to-process-all-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","simulation"]
ac_rate: 31.693989071038253
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-total-cost-to-process-all-elements/"
leetcode_com_url: "https://leetcode.com/problems/minimum-total-cost-to-process-all-elements/"
---

# 3987. 处理所有元素的成本 / Minimum Total Cost to Process All Elements

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

初始时，你拥有 `k` 单位的资源。

你必须从左到右依次处理 `nums` 中的元素。处理第 `i` 个元素需要消耗 `nums[i]` 单位的资源。

如果当前可用资源少于 `nums[i]`，你可以执行一次操作，使可用资源增加 `k`。`k` 的值固定不变。第一次执行该操作的成本为 1，第二次的成本为 2，依此类推。

处理完第 `i` 个元素后，可用资源会减少 `nums[i]`。

返回处理完所有元素所需的 **最小总成本**。由于答案可能很大，请返回其对 `109 + 7` 取模后的结果。

**示例 1：**

**输入：** nums = \[1,2,3,4\], k = 4

**输出：** 3

**解释：**

- 处理完 `nums[0]` 后，剩余资源为 `4 - 1 = 3`。
- 处理完 `nums[1]` 后，剩余资源为 `3 - 2 = 1`。
- 由于 `nums[2] = 3`，而当前只有 1 单位资源，因此执行第一次操作，成本为 1。处理完 `nums[2]` 后，剩余资源为 `1 + 4 - 3 = 2`。
- 由于 `nums[3] = 4`，而当前只有 2 单位资源，因此执行第二次操作，成本为 2。此时资源增加到 `2 + 4 = 6`，足以处理 `nums[3]`。
- 因此，总成本为 `1 + 2 = 3`。

**示例 2：**

**输入：** nums = \[1,1,7,14\], k = 4

**输出：** 15

**解释：**

- 处理完 `nums[0]` 后，剩余资源为 `4 - 1 = 3`。
- 处理完 `nums[1]` 后，剩余资源为 `3 - 1 = 2`。
- 由于 `nums[2] = 7`，而当前只有 2 单位资源，因此执行两次操作，成本为 `1 + 2 = 3`。处理完 `nums[2]` 后，剩余资源为 `2 + 4 + 4 - 7 = 3`。
- 由于 `nums[3] = 14`，而当前只有 3 单位资源，因此执行三次操作，成本为 `3 + 4 + 5 = 12`。此时资源增加到 `3 + 4 + 4 + 4 = 15`，足以处理 `nums[3]`。
- 因此，总成本为 `3 + 12 = 15`。

**示例 3：**

**输入：** nums = \[1,2,3,4\], k = 10

**输出：** 0

**解释：**

初始的 10 单位资源足以处理所有元素，无需执行任何操作。因此，所需总成本为 0。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## English Statement

You are given an integer array `nums` and an integer `k`.

Initially, you have `k` units of resources.

You must process the elements of `nums` from left to right. To process the `ith` element, you need `nums[i]` resources.

If your available resources are less than `nums[i]`, you may perform an operation that increases your available resources by `k`. The value of `k` is fixed and does not change throughout the process. The first such operation incurs a cost of 1, the second incurs a cost of 2, and so on.

After processing the `ith` element, your available resources decrease by `nums[i]`.

Return an integer denoting the **minimum total cost** required to process all elements. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[1,2,3,4\], k = 4

**Output:** 3

**Explanation:**

- After processing `nums[0]`, we have `4 - 1 = 3` units of resources left.
- After processing `nums[1]`, we have `3 - 2 = 1` unit of resources left.
- Since `nums[2] = 3` and only 1 unit of resources is available, we perform the first operation costing 1. After processing `nums[2]`, we have `1 + 4 - 3 = 2` units of resources left.
- Since `nums[3] = 4` and only 2 units of resources are available, we perform the second operation costing 2, to have `2 + 4 = 6` units of resources, which is enough to process `nums[3]`.
- Thus, the total cost is `1 + 2 = 3`.

**Example 2:**

**Input:** nums = \[1,1,7,14\], k = 4

**Output:** 15

**Explanation:**

- After processing `nums[0]`, we have `4 - 1 = 3` units of resources left.
- After processing `nums[1]`, we have `3 - 1 = 2` units of resources left.
- Since `nums[2] = 7` and only 2 units of resources are available, we perform two operations costing `1 + 2 = 3`. After processing `nums[2]`, we have `2 + 4 + 4 - 7 = 3` units of resources left.
- Since `nums[3] = 14` and only 3 units of resources are available, we perform three operations costing `3 + 4 + 5 = 12`, to have `3 + 4 + 4 + 4 = 15` units of resources, which is enough to process `nums[3]`.
- Thus, the total cost is `3 + 12 = 15`.

**Example 3:**

**Input:** nums = \[1,2,3,4\], k = 10

**Output:** 0

**Explanation:**

To process all elements, we can use the initial 10 units of resources without performing any operations. Thus, the total cost required is 0.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## Hints

- Perform an operation only when the current resources are less than the next required value.
- If `x` more operations are needed after already performing `cnt` operations, their cost is `(cnt + 1) + (cnt + 2) + ... + (cnt + x)`.
- Use the arithmetic progression formula to add this cost efficiently, then update the current resources and continue scanning `nums`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumCost(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumCost(vector<int>& nums, int k) {
        
    }
};
```

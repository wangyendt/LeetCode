---
id: "3862"
slug: "find-the-smallest-balanced-index"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 24.966153846153848
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-smallest-balanced-index/"
leetcode_com_url: "https://leetcode.com/problems/find-the-smallest-balanced-index/"
---

# 3862. 找出最小平衡下标 / Find the Smallest Balanced Index

## 中文题目

给你一个整数数组 `nums`。

如果某个下标 `i` 满足以下条件，则称其为 **平衡下标**： `i` 左侧所有元素的总和等于 `i` 右侧所有元素的乘积。

如果左侧没有元素，则总和视为 0。同样，如果右侧没有元素，则乘积视为 1。

要求返回最小的 **平衡下标**，如果不存在平衡下标，则返回 -1。

**示例 1：**

**输入：** nums = \[2,1,2\]

**输出：** 1

**解释：**

对于下标 `i = 1`：

- 左侧总和 = `nums[0] = 2`
- 右侧乘积 = `nums[2] = 2`
- 由于左侧总和等于右侧乘积，下标 1 是平衡下标。

没有更小的下标满足条件，因此答案是 1。

**示例 2：**

**输入：** nums = \[2,8,2,2,5\]

**输出：** 2

**解释：**

对于下标 `i = 2`：

- 左侧总和 = `2 + 8 = 10`
- 右侧乘积 = `2 * 5 = 10`
- 由于左侧总和等于右侧乘积，下标 2 是平衡下标。

没有更小的下标满足条件，因此答案是 2。

**示例 3：**

**输入：** nums = \[1\]

**输出：** -1

对于下标 `i = 0`：

- 左侧为空，因此左侧总和为 0。
- 右侧为空，因此右侧乘积为 1。
- 由于左侧总和不等于右侧乘积，下标 0 不是平衡下标。

因此，不存在平衡下标，答案是 -1。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

An index `i` is **balanced** if the sum of elements **strictly** to the left of `i` equals the product of elements **strictly** to the right of `i`.

If there are no elements to the left, the sum is considered as 0. Similarly, if there are no elements to the right, the product is considered as 1.

Return an integer denoting the **smallest** balanced index. If no balanced index exists, return -1.

**Example 1:**

**Input:** nums = \[2,1,2\]

**Output:** 1

**Explanation:**

For index `i = 1`:

- Left sum = `nums[0] = 2`
- Right product = `nums[2] = 2`
- Since the left sum equals the right product, index 1 is balanced.

No smaller index satisfies the condition, so the answer is 1.

**Example 2:**

**Input:** nums = \[2,8,2,2,5\]

**Output:** 2

**Explanation:**

For index `i = 2`:

- Left sum = `2 + 8 = 10`
- Right product = `2 * 5 = 10`
- Since the left sum equals the right product, index 2 is balanced.

No smaller index satisfies the condition, so the answer is 2.

**Example 3:**

**Input:** nums = \[1\]

**Output:** -1

For index `i = 0`:

- The left side is empty, so the left sum is 0.
- The right side is empty, so the right product is 1.
- Since the left sum does not equal the right product, index 0 is not balanced.

Therefore, no balanced index exists and the answer is -1.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Compute prefix sums for elements to the left of each index.
- Compute suffix products for elements to the right with overflow checks.
- Check each index `i` where left sum == right product.
- Return the smallest such index, or `-1` if none exists.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestBalancedIndex(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestBalancedIndex(vector<int>& nums) {
        
    }
};
```

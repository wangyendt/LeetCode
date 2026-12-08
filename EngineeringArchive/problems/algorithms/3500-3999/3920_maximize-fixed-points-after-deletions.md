---
id: "3920"
slug: "maximize-fixed-points-after-deletions"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 39.049394221808015
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-fixed-points-after-deletions/"
leetcode_com_url: "https://leetcode.com/problems/maximize-fixed-points-after-deletions/"
---

# 3920. 删除元素后最大固定点数目 / Maximize Fixed Points After Deletions

## 中文题目

给你一个整数数组 `nums`。

如果 `nums[i] == i`，则位置 `i` 被称为 **固定点**。

允许你从数组中删除 **任意** 数量的元素（包括零个）。在每次删除后，剩余元素 **向左移动**，并且下标从 0 开始重新分配。

返回一个整数，表示在执行任意次数的删除操作后，可以获得的 **最大** 固定点数量。

**示例 1：**

**输入：** nums = \[0,2,1\]

**输出：** 2

**解释：**

- 删除 `nums[1] = 2`。数组变为 `[0, 1]`。
- 现在，`nums[0] = 0` 且 `nums[1] = 1`，因此两个下标都是固定点。
- 因此，答案为 2。

**示例 2：**

**输入：** nums = \[3,1,2\]

**输出：** 2

**解释：**

- 不删除任何元素。数组保持为 `[3, 1, 2]`。
- 此时，`nums[1] = 1` 且 `nums[2] = 2`，因此这些下标是固定点。
- 因此，答案为 2。

**示例 3：**

**输入：** nums = \[1,0,1,2\]

**输出：** 3

**解释：**

- 删除 `nums[0] = 1`。数组变为 `[0, 1, 2]`。
- 现在，`nums[0] = 0`，`nums[1] = 1`，且 `nums[2] = 2`，因此所有下标都是固定点。
- 因此，答案为 3。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A position `i` is called a **fixed point** if `nums[i] == i`.

You are allowed to delete **any** number of elements (including zero) from the array. After each deletion, the remaining elements **shift left**, and indices are reassigned starting from 0.

Return an integer denoting the **maximum** number of fixed points that can be achieved after performing any number of deletions.

**Example 1:**

**Input:** nums = \[0,2,1\]

**Output:** 2

**Explanation:**

- Delete `nums[1] = 2`. The array becomes `[0, 1]`.
- Now, `nums[0] = 0` and `nums[1] = 1`, so both indices are fixed points.
- Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[3,1,2\]

**Output:** 2

**Explanation:**

- Do not delete any elements. The array remains `[3, 1, 2]`.
- Here, `nums[1] = 1` and `nums[2] = 2`, so these indices are fixed points.
- Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[1,0,1,2\]

**Output:** 3

**Explanation:**

- Delete `nums[0] = 1`. The array becomes `[0, 1, 2]`.
- Now, `nums[0] = 0`, `nums[1] = 1`, and `nums[2] = 2`, so all indices are fixed points.
- Thus, the answer is 3.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- An element can become a fixed point only if `i >= nums[i]`.
- Two indices `i` and `j` can both be fixed points if they satisfy the first condition and `i - nums[i] < j - nums[j]`.
- Find the longest possible increasing subsequence from those indices.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxFixedPoints(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFixedPoints(vector<int>& nums) {
        
    }
};
```

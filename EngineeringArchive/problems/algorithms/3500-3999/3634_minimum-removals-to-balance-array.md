---
id: "3634"
slug: "minimum-removals-to-balance-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","sorting","sliding-window"]
ac_rate: 47.91551798076334
likes: 69
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-removals-to-balance-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-removals-to-balance-array/"
---

# 3634. 使数组平衡的最少移除数目 / Minimum Removals to Balance Array

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

如果一个数组的 **最大** 元素的值 **至多** 是其 **最小** 元素的 `k` 倍，则该数组被称为是 **平衡** 的。

你可以从 `nums` 中移除 **任意** 数量的元素，但不能使其变为 **空** 数组。

返回为了使剩余数组平衡，需要移除的元素的 **最小** 数量。

**注意：**大小为 1 的数组被认为是平衡的，因为其最大值和最小值相等，且条件总是成立。

**示例 1:**

**输入：**nums = \[2,1,5\], k = 2

**输出：**1

**解释：**

- 移除 `nums[2] = 5` 得到 `nums = [2, 1]`。
- 现在 `max = 2`, `min = 1`，且 `max <= min * k`，因为 `2 <= 1 * 2`。因此，答案是 1。

**示例 2:**

**输入：**nums = \[1,6,2,9\], k = 3

**输出：**2

**解释：**

- 移除 `nums[0] = 1` 和 `nums[3] = 9` 得到 `nums = [6, 2]`。
- 现在 `max = 6`, `min = 2`，且 `max <= min * k`，因为 `6 <= 2 * 3`。因此，答案是 2。

**示例 3:**

**输入：**nums = \[4,6\], k = 2

**输出：**0

**解释：**

- 由于 `nums` 已经平衡，因为 `6 <= 4 * 2`，所以不需要移除任何元素。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 105`

## English Statement

You are given an integer array `nums` and an integer `k`.

An array is considered **balanced** if the value of its **maximum** element is **at most** `k` times the **minimum** element.

You may remove **any** number of elements from `nums`​​​​​​​ without making it **empty**.

Return the **minimum** number of elements to remove so that the remaining array is balanced.

**Note:** An array of size 1 is considered balanced as its maximum and minimum are equal, and the condition always holds true.

**Example 1:**

**Input:** nums = \[2,1,5\], k = 2

**Output:** 1

**Explanation:**

- Remove `nums[2] = 5` to get `nums = [2, 1]`.
- Now `max = 2`, `min = 1` and `max <= min * k` as `2 <= 1 * 2`. Thus, the answer is 1.

**Example 2:**

**Input:** nums = \[1,6,2,9\], k = 3

**Output:** 2

**Explanation:**

- Remove `nums[0] = 1` and `nums[3] = 9` to get `nums = [6, 2]`.
- Now `max = 6`, `min = 2` and `max <= min * k` as `6 <= 2 * 3`. Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[4,6\], k = 2

**Output:** 0

**Explanation:**

- Since `nums` is already balanced as `6 <= 4 * 2`, no elements need to be removed.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 105`

## Hints

- Sort `nums` and use two pointers `i` and `j` so that the window's minimum is `nums[i]` and maximum is `nums[j]`.
- Expand `j` while `nums[j] <= k * nums[i]` to maximize the balanced window; answer = `n - (j - i + 1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minRemoval(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRemoval(vector<int>& nums, int k) {
        
    }
};
```

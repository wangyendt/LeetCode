---
id: "3942"
slug: "minimum-operations-to-sort-a-permutation"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 52.551804935198064
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-sort-a-permutation/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-sort-a-permutation/"
---

# 3942. 排序排列的最少操作数 / Minimum Operations to Sort a Permutation

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是区间 `[0..n - 1]` 中所有数字的一个**排列**。

你 **只能** 执行以下操作：

- **反转** 整个数组。
- **左旋一位**：将第一个元素移动到数组末尾，其余元素整体向左移动一位。

返回将数组按 **递增** 顺序排序所需的 **最少** 操作次数。如果仅使用给定操作无法将数组排序，则返回 `-1`。

**排列** 是数组中所有元素的一种重新排列。

**示例 1：**

**输入：** nums = \[0,2,1\]

**输出：** 2

**解释：**

- 左旋一位：`[2, 1, 0]`
- 反转数组：`[0, 1, 2]`

数组在 2 次操作后变为有序，这是最少操作次数。

**示例 2：**

**输入：** nums = \[1,0,2\]

**输出：** 2

**解释：**

- 反转数组：`[2, 0, 1]`
- 左旋一位：`[0, 1, 2]`

数组在 2 次操作后变为有序，这是最少操作次数。

**示例 3：**

**输入：** nums = \[2,0,1,3\]

**输出：** -1

**解释：**

无法将该数组变为 `[0, 1, 2, 3]`。因此答案为 `-1`。

**提示：**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= n - 1`
- `nums` 是从 0 到 `n - 1` 的整数排列。

## English Statement

You are given an integer array `nums` of length `n`, where `nums` is a permutation of the integers from 0 to `n - 1`.

You may perform **only** the following operations:

- **Reverse** the entire array.
- **Rotate Left by One**: Move the first element to the end of the array, and rest elements to left by one position.

Return an integer denoting the **minimum** number of operations required to sort the array in **increasing** order. If it is **not possible** to sort the array using only the given operations, return -1.

**Example 1:**

**Input:** nums = \[0,2,1\]

**Output:** 2

**Explanation:**

- Rotate Left by one: `[2, 1, 0]`
- Reverse the array: `[0, 1, 2]`

The array becomes sorted in 2 operations, which is minimal.

**Example 2:**

**Input:** nums = \[1,0,2\]

**Output:** 2

**Explanation:**

- Reverse the array: `[2, 0, 1]`
- Rotate Left by one: `[0, 1, 2]`

The array becomes sorted in 2 operations, which is minimal.

**Example 3:**

**Input:** nums = \[2,0,1,3\]

**Output:** -1

**Explanation:**

It is impossible to reach `[0, 1, 2, 3]`. Thus, the answer is -1.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `0 <= nums[i] <= n - 1`
- `nums` is a permutation of integers from 0 to `n - 1`.

## Hints

- **1a. (Case Analysis)** The operations generate only rotations of `nums` and rotations of `reverse(nums)`.
- **1b. (Case Analysis)** So sorting is possible if and only if `nums` is a rotation of increasing order, or a rotation of decreasing order.
- **1c. (Case Analysis)** If `nums` is increasing cyclically and `nums[i] = 0`, then rotating left `i` times sorts the array, or we may reverse, rotate, then reverse again. Take the minimum between these possibilities.
- **1d. (Case Analysis)** If `nums` is decreasing cyclically, try both possibilities: reverse first, or rotate first and then reverse. Take the minimum valid cost.
- **2a. (Breadth-First Search)** As follows from Hint 1a and 1b, each reachable array can be represented as a state. Since all reachable arrays belong to one of two families, we can compress a state into `(type, shift)`. `type = 0`: a rotation of the original array. `type = 1`: a rotation of the reversed array. `shift` denotes the number of left rotations applied within that family.
- **2b. (Breadth-First Search)** A left rotation changes `shift` to `(shift + 1) % n`. A reverse toggles `type`, while also changing the corresponding `shift` to `(n - shift) % n`.
- **2c. (Breadth-First Search)** Build a graph on these `2n` states using the two allowed operations, then run BFS from `(0, 0)` to the state representing the input array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```

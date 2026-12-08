---
id: "4083"
slug: "minimum-deletions-to-make-array-sharp"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 85.3258081067214
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletions-to-make-array-sharp/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletions-to-make-array-sharp/"
---

# 4083. 使相邻元素按位异或非零的最少删除次数 / Minimum Deletions to Make Array Sharp

## 中文题目

给你一个整数数组 `nums`。

你可以从 `nums` 中删除任意数量的元素。剩余元素保持原有的相对顺序。

如果结果数组 `a` 中每一对 **相邻** 元素的 **按位异或** 结果都 **不为 0**，则称数组 `a` 是 **相邻异或非零数组** 。也就是说，对于每个满足 `0 <= i < a.length - 1` 的下标 `i`，都有 `a[i] XOR a[i + 1] != 0`。长度不超过 1 的数组也被视为相邻异或非零数组。

返回使 `nums` 变为相邻异或非零数组所需的 **最少** 删除次数。

**按位异或** 会逐位比较两个整数对应的二进制位。如果对应位不同，则结果中的该位为 1；否则为 0。

**示例 1：**

**输入：** nums = \[1,1,2,2,2,3\]

**输出：** 3

**解释：**

- 下标对 `(0, 1)`、`(2, 3)` 和 `(3, 4)` 对应元素的异或结果均为 0。
- 删除一个 1 和两个 2 后，得到 `[1, 2, 3]`，其中 `1 XOR 2 == 3` 且 `2 XOR 3 == 1`，两者都不为 0。因此，答案为 3。

**示例 2：**

**输入：** nums = \[4,4,9,4\]

**输出：** 1

**解释：**

- 下标对 `(0, 1)` 对应元素的异或结果为 0。
- 删除这两个 4 中的任意一个后，得到 `[4, 9, 4]`，其中 `4 XOR 9 == 13` 且 `9 XOR 4 == 13`，两者都不为 0。

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

You may delete any number of elements from `nums`. The remaining elements keep their original order.

The resulting array `a` is **sharp** if the **bitwise XOR** of every pair of **adjacent** elements is **non-zero**. That is, `a[i] XOR a[i + 1] != 0` for every index `i` such that `0 <= i < a.length - 1`. An array with **at most** one element is sharp.

Return the **minimum** number of deletions needed to make `nums` sharp.

**Bitwise XOR** compares the corresponding bits of two integers. A bit in the result is 1 if the corresponding bits differ, and 0 otherwise.

**Example 1:**

**Input:** nums = \[1,1,2,2,2,3\]

**Output:** 3

**Explanation:**

- The pairs at indices `(0, 1)`, `(2, 3)`, and `(3, 4)` each have an XOR of 0.
- Deleting one 1 and two 2s leaves `[1, 2, 3]`, where `1 XOR 2 == 3` and `2 XOR 3 == 1` are both non-zero. Therefore, the answer is 3.

**Example 2:**

**Input:** nums = \[4,4,9,4\]

**Output:** 1

**Explanation:**

- The pair at indices `(0, 1)` has an XOR of 0.
- Deleting either of these two 4s leaves `[4, 9, 4]`, where `4 XOR 9 == 13` and `9 XOR 4 == 13` are both non-zero.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- The XOR of two integers is zero exactly when they are equal. Therefore, adjacent retained elements must have different values.
- Keep exactly one element from each maximal run of equal values. The number of deletions equals the number of adjacent equal pairs in the original array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDeletions(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDeletions(vector<int>& nums) {
        
    }
};
```

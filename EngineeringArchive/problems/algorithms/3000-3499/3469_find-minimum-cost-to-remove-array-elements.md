---
id: "3469"
slug: "find-minimum-cost-to-remove-array-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 35.84702810628168
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-cost-to-remove-array-elements/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-cost-to-remove-array-elements/"
---

# 3469. 移除所有数组元素的最小代价 / Find Minimum Cost to Remove Array Elements

## 中文题目

给你一个整数数组 `nums`。你的任务是在每一步中执行以下操作之一，直到 `nums` 为空，从而移除 **所有元素** ：

- 从 `nums` 的前三个元素中选择任意两个元素并移除它们。此操作的成本为移除的两个元素中的 **最大值** 。
- 如果 `nums` 中剩下的元素少于三个，则一次性移除所有剩余元素。此操作的成本为剩余元素中的 **最大值** 。

返回移除所有元素所需的**最小**成本。

**示例 1**

**输入：**nums = \[6,2,8,4\]

**输出：**12

**解释：**

初始时，`nums = [6, 2, 8, 4]`。

- 在第一次操作中，移除 `nums[0] = 6` 和 `nums[2] = 8`，操作成本为 `max(6, 8) = 8`。现在，`nums = [2, 4]`。
- 在第二次操作中，移除剩余元素，操作成本为 `max(2, 4) = 4`。

移除所有元素的成本为 `8 + 4 = 12`。这是移除 `nums` 中所有元素的最小成本。所以输出 12。

**示例 2**

**输入：**nums = \[2,1,3,3\]

**输出：**5

**解释：**

初始时，`nums = [2, 1, 3, 3]`。

- 在第一次操作中，移除 `nums[0] = 2` 和 `nums[1] = 1`，操作成本为 `max(2, 1) = 2`。现在，`nums = [3, 3]`。
- 在第二次操作中，移除剩余元素，操作成本为 `max(3, 3) = 3`。

移除所有元素的成本为 `2 + 3 = 5`。这是移除 `nums` 中所有元素的最小成本。因此，输出是 5。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums`. Your task is to remove **all elements** from the array by performing one of the following operations at each step until `nums` is empty:

- Choose any two elements from the first three elements of `nums` and remove them. The cost of this operation is the **maximum** of the two elements removed.
- If fewer than three elements remain in `nums`, remove all the remaining elements in a single operation. The cost of this operation is the **maximum** of the remaining elements.

Return the **minimum** cost required to remove all the elements.

**Example 1:**

**Input:** nums = \[6,2,8,4\]

**Output:** 12

**Explanation:**

Initially, `nums = [6, 2, 8, 4]`.

- In the first operation, remove `nums[0] = 6` and `nums[2] = 8` with a cost of `max(6, 8) = 8`. Now, `nums = [2, 4]`.
- In the second operation, remove the remaining elements with a cost of `max(2, 4) = 4`.

The cost to remove all elements is `8 + 4 = 12`. This is the minimum cost to remove all elements in `nums`. Hence, the output is 12.

**Example 2:**

**Input:** nums = \[2,1,3,3\]

**Output:** 5

**Explanation:**

Initially, `nums = [2, 1, 3, 3]`.

- In the first operation, remove `nums[0] = 2` and `nums[1] = 1` with a cost of `max(2, 1) = 2`. Now, `nums = [3, 3]`.
- In the second operation remove the remaining elements with a cost of `max(3, 3) = 3`.

The cost to remove all elements is `2 + 3 = 5`. This is the minimum cost to remove all elements in `nums`. Hence, the output is 5.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106`

## Hints

- Can we use dynamic programming here?
- Use dynamic programming. The process guarantees that the remaining elements form a prefix of the array with at most one previous element.
- Define the state as `dp[i][j]`, where `i` represents the last remaining element and `j` represents the starting index of the current prefix.

## Similar Questions

- [删除元素后和的最小差值](https://leetcode.cn/problems/minimum-difference-in-sums-after-removal-of-elements/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<int>& nums) {
        
    }
};
```

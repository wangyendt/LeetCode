---
id: "3834"
slug: "merge-adjacent-equal-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","simulation"]
ac_rate: 50.39129371484471
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/merge-adjacent-equal-elements/"
leetcode_com_url: "https://leetcode.com/problems/merge-adjacent-equal-elements/"
---

# 3834. 合并相邻且相等的元素 / Merge Adjacent Equal Elements

## 中文题目

给你一个整数数组 `nums`。

你需要 **重复** 执行以下合并操作，直到无法再进行任何更改：

- 如果数组中存在 **两个相邻且相等的元素**，选择当前数组中 **最左侧** 的这对相邻元素，并用它们的 **和** 替换它们。

每次合并操作后，数组的大小 **减少** 1。对更新后的数组重复此过程，直到无法再进行任何操作。

返回完成所有可能的合并操作后的最终数组。

**示例 1：**

**输入：** nums = \[3,1,1,2\]

**输出：** \[3,4\]

**解释：**

- 中间的两个元素相等，将它们合并为 `1 + 1 = 2`，结果为 `[3, 2, 2]`。
- 最后的两个元素相等，将它们合并为 `2 + 2 = 4`，结果为 `[3, 4]`。
- 不再存在相邻且相等的元素。因此，答案为 `[3, 4]`。

**示例 2：**

**输入：** nums = \[2,2,4\]

**输出：** \[8\]

**解释：**

- 前两个元素相等，将它们合并为 `2 + 2 = 4`，结果为 `[4, 4]`。
- 前两个元素相等，将它们合并为 `4 + 4 = 8`，结果为 `[8]`。

**示例 3：**

**输入：** nums = \[3,7,5\]

**输出：** \[3,7,5\]

**解释：**

数组中没有相邻且相等的元素，因此不执行任何操作。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

You must **repeatedly** apply the following merge operation until no more changes can be made:

- If any **two adjacent elements are equal**, choose the **leftmost** such adjacent pair in the current array and replace them with a single element equal to their **sum**.

After each merge operation, the array size **decreases** by 1. Repeat the process on the updated array until no more changes can be made.

Return the final array after all possible merge operations.

**Example 1:**

**Input:** nums = \[3,1,1,2\]

**Output:** \[3,4\]

**Explanation:**

- The middle two elements are equal and merged into `1 + 1 = 2`, resulting in `[3, 2, 2]`.
- The last two elements are equal and merged into `2 + 2 = 4`, resulting in `[3, 4]`.
- No adjacent equal elements remain. Thus, the answer is `[3, 4]`.

**Example 2:**

**Input:** nums = \[2,2,4\]

**Output:** \[8\]

**Explanation:**

- The first two elements are equal and merged into `2 + 2 = 4`, resulting in `[4, 4]`.
- The first two elements are equal and merged into `4 + 4 = 8`, resulting in `[8]`.

**Example 3:**

**Input:** nums = \[3,7,5\]

**Output:** \[3,7,5\]

**Explanation:**

There are no adjacent equal elements in the array, so no operations are performed.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`​​​​​​​

## Hints

- Process the array from left to right using a stack-like structure
- When the current value equals the top of the stack, merge them by replacing with their sum and continue checking
- The remaining stack elements form the final array

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def mergeAdjacent(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> mergeAdjacent(vector<int>& nums) {
        
    }
};
```

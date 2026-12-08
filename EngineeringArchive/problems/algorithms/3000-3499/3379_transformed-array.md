---
id: "3379"
slug: "transformed-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 66.7496066449559
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transformed-array/"
leetcode_com_url: "https://leetcode.com/problems/transformed-array/"
---

# 3379. 转换数组 / Transformed Array

## 中文题目

给你一个整数数组 `nums`，它表示一个循环数组。请你遵循以下规则创建一个大小 **相同** 的新数组 `result` ：

对于每个下标 `i`（其中 `0 <= i < nums.length`），独立执行以下操作：

- 如果 `nums[i] > 0`：从下标 `i` 开始，向 **右** 移动 `nums[i]` 步，在循环数组中落脚的下标对应的值赋给 `result[i]`。
- 如果 `nums[i] < 0`：从下标 `i` 开始，向 **左** 移动 `abs(nums[i])` 步，在循环数组中落脚的下标对应的值赋给 `result[i]`。
- 如果 `nums[i] == 0`：将 `nums[i]` 的值赋给 `result[i]`。

返回新数组 `result`。

**注意：**由于 `nums` 是循环数组，向右移动超过最后一个元素时将回到开头，向左移动超过第一个元素时将回到末尾。

**示例 1：**

**输入：** nums = \[3,-2,1,1\]

**输出：** \[1,1,1,3\]

**解释：**

- 对于 `nums[0]` 等于 3，向右移动 3 步到 `nums[3]`，因此 `result[0]` 为 1。
- 对于 `nums[1]` 等于 -2，向左移动 2 步到 `nums[3]`，因此 `result[1]` 为 1。
- 对于 `nums[2]` 等于 1，向右移动 1 步到 `nums[3]`，因此 `result[2]` 为 1。
- 对于 `nums[3]` 等于 1，向右移动 1 步到 `nums[0]`，因此 `result[3]` 为 3。

**示例 2：**

**输入：** nums = \[-1,4,-1\]

**输出：** \[-1,-1,4\]

**解释：**

- 对于 `nums[0]` 等于 -1，向左移动 1 步到 `nums[2]`，因此 `result[0]` 为 -1。
- 对于 `nums[1]` 等于 4，向右移动 4 步到 `nums[2]`，因此 `result[1]` 为 -1。
- 对于 `nums[2]` 等于 -1，向左移动 1 步到 `nums[1]`，因此 `result[2]` 为 4。

**提示：**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` that represents a circular array. Your task is to create a new array `result` of the **same** size, following these rules:

For each index `i` (where `0 <= i < nums.length`), perform the following **independent** actions:

- If `nums[i] > 0`: Start at index `i` and move `nums[i]` steps to the **right** in the circular array. Set `result[i]` to the value at the index where you land.
- If `nums[i] < 0`: Start at index `i` and move `abs(nums[i])` steps to the **left** in the circular array. Set `result[i]` to the value at the index where you land.
- If `nums[i] == 0`: Set `result[i]` to `nums[i]`.

Return the new array `result`.

**Note:** Since `nums` is circular, moving past the last element wraps around to the beginning, and moving before the first element wraps back to the end.

**Example 1:**

**Input:** nums = \[3,-2,1,1\]

**Output:** \[1,1,1,3\]

**Explanation:**

- For `nums[0]` that is equal to 3, If we move 3 steps to right, we reach `nums[3]`. So `result[0]` should be 1.
- For `nums[1]` that is equal to -2, If we move 2 steps to left, we reach `nums[3]`. So `result[1]` should be 1.
- For `nums[2]` that is equal to 1, If we move 1 step to right, we reach `nums[3]`. So `result[2]` should be 1.
- For `nums[3]` that is equal to 1, If we move 1 step to right, we reach `nums[0]`. So `result[3]` should be 3.

**Example 2:**

**Input:** nums = \[-1,4,-1\]

**Output:** \[-1,-1,4\]

**Explanation:**

- For `nums[0]` that is equal to -1, If we move 1 step to left, we reach `nums[2]`. So `result[0]` should be -1.
- For `nums[1]` that is equal to 4, If we move 4 steps to right, we reach `nums[2]`. So `result[1]` should be -1.
- For `nums[2]` that is equal to -1, If we move 1 step to left, we reach `nums[1]`. So `result[2]` should be 4.

**Constraints:**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- Simulate the operations as described in the statement

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> constructTransformedArray(vector<int>& nums) {
        
    }
};
```

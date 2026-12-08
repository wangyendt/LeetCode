---
id: "3354"
slug: "make-array-elements-equal-to-zero"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","prefix-sum","simulation"]
ac_rate: 60.84130709514353
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/make-array-elements-equal-to-zero/"
leetcode_com_url: "https://leetcode.com/problems/make-array-elements-equal-to-zero/"
---

# 3354. 使数组元素等于零 / Make Array Elements Equal to Zero

## 中文题目

给你一个整数数组 `nums` 。

开始时，选择一个满足 `nums[curr] == 0` 的起始位置 `curr` ，并选择一个移动 **方向** ：向左或者向右。

此后，你需要重复下面的过程：

- 如果 `curr` 超过范围 `[0, n - 1]` ，过程结束。
- 如果 `nums[curr] == 0` ，沿当前方向继续移动：如果向右移，则 **递增** `curr` ；如果向左移，则 **递减** `curr` 。
- 如果 `nums[curr] > 0`:

  - 将 `nums[curr]` 减 1 。
  - **反转** 移动方向（向左变向右，反之亦然）。
  - 沿新方向移动一步。

如果在结束整个过程后，`nums` 中的所有元素都变为 0 ，则认为选出的初始位置和移动方向 **有效** 。

返回可能的有效选择方案数目。

**示例 1：**

**输入：**nums = \[1,0,2,0,3\]

**输出：**2

**解释：**

可能的有效选择方案如下：

- 选择 `curr = 3` 并向左移动。

  - `[1,0,2,0,3] -> [1,0,2,0,3] -> [1,0,1,0,3] -> [1,0,1,0,3] -> [1,0,1,0,2] -> [1,0,1,0,2] -> [1,0,0,0,2] -> [1,0,0,0,2] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,0]`.
- 选择 `curr = 3` 并向右移动。

  - `[1,0,2,0,3] -> [1,0,2,0,3] -> [1,0,2,0,2] -> [1,0,2,0,2] -> [1,0,1,0,2] -> [1,0,1,0,2] -> [1,0,1,0,1] -> [1,0,1,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [0,0,0,0,0].`

**示例 2：**

**输入：**nums = \[2,3,4,0,4,1,0\]

**输出：**0

**解释：**

不存在有效的选择方案。

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`
- 至少存在一个元素 `i` 满足 `nums[i] == 0` 。

## English Statement

You are given an integer array `nums`.

Start by selecting a starting position `curr` such that `nums[curr] == 0`, and choose a movement **direction** of either left or right.

After that, you repeat the following process:

- If `curr` is out of the range `[0, n - 1]`, this process ends.
- If `nums[curr] == 0`, move in the current direction by **incrementing** `curr` if you are moving right, or **decrementing** `curr` if you are moving left.
- Else if `nums[curr] > 0`:

  - Decrement `nums[curr]` by 1.
  - **Reverse** your movement direction (left becomes right and vice versa).
  - Take a step in your new direction.

A selection of the initial position `curr` and movement direction is considered **valid** if every element in `nums` becomes 0 by the end of the process.

Return the number of possible **valid** selections.

**Example 1:**

**Input:** nums = \[1,0,2,0,3\]

**Output:** 2

**Explanation:**

The only possible valid selections are the following:

- Choose `curr = 3`, and a movement direction to the left.

  - `[1,0,2,0,3] -> [1,0,2,0,3] -> [1,0,1,0,3] -> [1,0,1,0,3] -> [1,0,1,0,2] -> [1,0,1,0,2] -> [1,0,0,0,2] -> [1,0,0,0,2] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,1] -> [0,0,0,0,0]`.
- Choose `curr = 3`, and a movement direction to the right.

  - `[1,0,2,0,3] -> [1,0,2,0,3] -> [1,0,2,0,2] -> [1,0,2,0,2] -> [1,0,1,0,2] -> [1,0,1,0,2] -> [1,0,1,0,1] -> [1,0,1,0,1] -> [1,0,0,0,1] -> [1,0,0,0,1] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [1,0,0,0,0] -> [0,0,0,0,0].`

**Example 2:**

**Input:** nums = \[2,3,4,0,4,1,0\]

**Output:** 0

**Explanation:**

There are no possible valid selections.

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`
- There is at least one element `i` where `nums[i] == 0`.

## Hints

- Since the constraints are very small, you can simulate the process described.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countValidSelections(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidSelections(vector<int>& nums) {
        
    }
};
```

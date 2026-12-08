---
id: "3936"
slug: "minimum-swaps-to-move-zeros-to-end"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 65.53812276355629
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-swaps-to-move-zeros-to-end/"
leetcode_com_url: "https://leetcode.com/problems/minimum-swaps-to-move-zeros-to-end/"
---

# 3936. 将 0 移到末尾的最少交换次数 / Minimum Swaps to Move Zeros to End

## 中文题目

给你一个整数数组 `nums` 。

在一步操作中，你可以选择任意两个 **不同** 的下标 `i` 和 `j` 并交换 `nums[i]` 和 `nums[j]` 。

返回将所有 0 移动到数组末尾所需的 **最少** 操作次数。

**示例 1：**

**输入：** nums = \[0,1,0,3,12\]

**输出：** 2

**解释：**

我们执行以下交换操作：

- 交换 `nums[0]` 和 `nums[3]` ，得到 `nums = [3, 1, 0, 0, 12]` 。
- 交换 `nums[2]` 和 `nums[4]` ，得到 `nums = [3, 1, 12, 0, 0]` 。

因此，答案是 2 。

**示例 2：**

**输入：** nums = \[0,1,0,2\]

**输出：** 1

**解释：**

我们执行以下交换操作：

- 交换 `nums[0]` 和 `nums[3]` ，得到 `nums = [2, 1, 0, 0]` 。

因此，答案是 1 。

**示例 3：**

**输入：** nums = \[1,2,0\]

**输出：** 0

**解释：**

数组已经满足条件。因此，不需要任何交换操作。

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

In one operation, you can choose any two **distinct** indices `i` and `j` and swap `nums[i]` and `nums[j]`.

Return an integer denoting the **minimum** number of operations required to move all 0s to the end of the array.

**Example 1:**

**Input:** nums = \[0,1,0,3,12\]

**Output:** 2

**Explanation:**

We perform the following swap operations:

- Swap `nums[0]` and `nums[3]`, giving `nums = [3, 1, 0, 0, 12]`.
- Swap `nums[2]` and `nums[4]`, giving `nums = [3, 1, 12, 0, 0]`.

Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[0,1,0,2\]

**Output:** 1

**Explanation:**

We perform the following swap operations:

- Swap `nums[0]` and `nums[3]`, giving `nums = [2, 1, 0, 0]`.

Thus, the answer is 1.

**Example 3:**

**Input:** nums = \[1,2,0\]

**Output:** 0

**Explanation:**

The array already satisfies the condition. Therefore, no swap operations are needed.

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Hints

- The values of non-zero elements do not matter. Convert the array to zeros and ones.
- All ones that are in positions where a zero should be must be swapped out.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSwaps(vector<int>& nums) {
        
    }
};
```

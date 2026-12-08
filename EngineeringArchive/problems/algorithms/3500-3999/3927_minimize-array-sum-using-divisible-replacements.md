---
id: "3927"
slug: "minimize-array-sum-using-divisible-replacements"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","math","number-theory"]
ac_rate: 42.07511139401655
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-array-sum-using-divisible-replacements/"
leetcode_com_url: "https://leetcode.com/problems/minimize-array-sum-using-divisible-replacements/"
---

# 3927. 可整除替换后的数组最小元素和 / Minimize Array Sum Using Divisible Replacements

## 中文题目

给你一个整数数组 `nums`。

你可以执行以下操作任意多次：

- 选择两个下标 `a` 和 `b`，且满足 `nums[a] % nums[b] == 0`。
- 将 `nums[a]` 替换为 `nums[b]`。

返回执行任意次操作后，数组可能得到的 **最小** 元素和。

**示例 1：**

**输入：** nums = \[3,6,2\]

**输出：** 7

**解释：**

- 选择 `a = 1`、`b = 2`，此时 `nums[a] = 6`，`nums[b] = 2`。由于 `6 % 2 == 0`，将 `nums[1]` 替换为 `nums[2]`。
- 数组变为 `[3, 2, 2]`。
- 之后无法再通过操作减少元素和。因此，最终元素和为 `3 + 2 + 2 = 7`。

**示例 2：**

**输入：** nums = \[4,2,8,3\]

**输出：** 9

**解释：**

- 选择 `a = 0`、`b = 1`，此时 `nums[a] = 4`，`nums[b] = 2`。由于 `4 % 2 == 0`，将 `nums[0]` 替换为 `nums[1]`。
- 选择 `a = 2`、`b = 1`，此时 `nums[a] = 8`，`nums[b] = 2`。由于 `8 % 2 == 0`，将 `nums[2]` 替换为 `nums[1]`。
- 数组变为 `[2, 2, 2, 3]`。
- 之后无法再通过操作减少元素和。因此，最终元素和为 `2 + 2 + 2 + 3 = 9`。

**示例 3：**

**输入：** nums = \[7,5,9\]

**输出：** 21

**解释：**

- 不存在满足 `nums[a] % nums[b] == 0` 的下标对 `(a, b)`。
- 因此，无法执行任何操作。元素和保持为 `7 + 5 + 9 = 21`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

You can perform the following operation any number of times:

- Choose two indices `a` and `b` such that `nums[a] % nums[b] == 0`.
- Replace `nums[a]` with `nums[b]`.

Return the **minimum** possible sum of the array after performing any number of operations.

**Example 1:**

**Input:** nums = \[3,6,2\]

**Output:** 7

**Explanation:**

- Choose `a = 1`, `b = 2`, where `nums[a] = 6` and `nums[b] = 2`. Since `6 % 2 == 0`, replace `nums[1]` with `nums[2]`.
- The array becomes `[3, 2, 2]`.
- No further operation reduces the sum. Thus, the final sum is `3 + 2 + 2 = 7`.

**Example 2:**

**Input:** nums = \[4,2,8,3\]

**Output:** 9

**Explanation:**

- Choose `a = 0`, `b = 1`, where `nums[a] = 4` and `nums[b] = 2`. Since `4 % 2 == 0`, replace `nums[0]` with `nums[1]`.
- Choose `a = 2`, `b = 1`, where `nums[a] = 8` and `nums[b] = 2`. Since `8 % 2 == 0`, replace `nums[2]` with `nums[1]`.
- The array becomes `[2, 2, 2, 3]`.
- No further operation reduces the sum. Thus, the final sum is `2 + 2 + 2 + 3 = 9`.

**Example 3:**

**Input:** nums = \[7,5,9\]

**Output:** 21

**Explanation:**

- There is no pair `(a, b)` such that `nums[a] % nums[b] == 0`.
- Hence, no operation can be performed. The sum remains `7 + 5 + 9 = 21`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 10​​​​​​​5`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minArraySum(vector<int>& nums) {
        
    }
};
```

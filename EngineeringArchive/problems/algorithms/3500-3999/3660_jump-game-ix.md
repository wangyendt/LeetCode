---
id: "3660"
slug: "jump-game-ix"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 42.70743936040471
likes: 54
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/jump-game-ix/"
leetcode_com_url: "https://leetcode.com/problems/jump-game-ix/"
---

# 3660. 跳跃游戏 IX / Jump Game IX

## 中文题目

给你一个整数数组 `nums`。

从任意下标 `i` 出发，你可以根据以下规则跳跃到另一个下标 `j`：

- 仅当 `nums[j] < nums[i]` 时，才允许跳跃到下标 `j`，其中 `j > i`。
- 仅当 `nums[j] > nums[i]` 时，才允许跳跃到下标 `j`，其中 `j < i`。

对于每个下标 `i`，找出从 `i` 出发且可以跳跃 **任意** 次，能够到达 `nums` 中的 **最大值** 是多少。

返回一个数组 `ans`，其中 `ans[i]` 是从下标 `i` 出发可以到达的**最大值**。

**示例 1:**

**输入:** nums = \[2,1,3\]

**输出:** \[2,2,3\]

**解释:**

- 对于 `i = 0`：没有跳跃方案可以获得更大的值。
- 对于 `i = 1`：跳到 `j = 0`，因为 `nums[j] = 2` 大于 `nums[i]`。
- 对于 `i = 2`：由于 `nums[2] = 3` 是 `nums` 中的最大值，没有跳跃方案可以获得更大的值。

因此，`ans = [2, 2, 3]`。

**示例 2:**

**输入:** nums = \[2,3,1\]

**输出:** \[3,3,3\]

**解释:**

- 对于 `i = 0`：向后跳到 `j = 2`，因为 `nums[j] = 1` 小于 `nums[i] = 2`，然后从 `i = 2` 跳到 `j = 1`，因为 `nums[j] = 3` 大于 `nums[2]`。
- 对于 `i = 1`：由于 `nums[1] = 3` 是 `nums` 中的最大值，没有跳跃方案可以获得更大的值。
- 对于 `i = 2`：跳到 `j = 1`，因为 `nums[j] = 3` 大于 `nums[2] = 1`。

因此，`ans = [3, 3, 3]`。

**提示:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

From any index `i`, you can jump to another index `j` under the following rules:

- Jump to index `j` where `j > i` is allowed only if `nums[j] < nums[i]`.
- Jump to index `j` where `j < i` is allowed only if `nums[j] > nums[i]`.

For each index `i`, find the **maximum** **value** in `nums` that can be reached by following **any** sequence of valid jumps starting at `i`.

Return an array `ans` where `ans[i]` is the **maximum** **value** reachable starting from index `i`.

**Example 1:**

**Input:** nums = \[2,1,3\]

**Output:** \[2,2,3\]

**Explanation:**

- For `i = 0`: No jump increases the value.
- For `i = 1`: Jump to `j = 0` as `nums[j] = 2` is greater than `nums[i]`.
- For `i = 2`: Since `nums[2] = 3` is the maximum value in `nums`, no jump increases the value.

Thus, `ans = [2, 2, 3]`.

**Example 2:**

**Input:** nums = \[2,3,1\]

**Output:** \[3,3,3\]

**Explanation:**

- For `i = 0`: Jump forward to `j = 2` as `nums[j] = 1` is less than `nums[i] = 2`, then from `i = 2` jump to `j = 1` as `nums[j] = 3` is greater than `nums[2]`.
- For `i = 1`: Since `nums[1] = 3` is the maximum value in `nums`, no jump increases the value.
- For `i = 2`: Jump to `j = 1` as `nums[j] = 3` is greater than `nums[2] = 1`.

Thus, `ans = [3, 3, 3]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109​​​​​​​`

## Hints

- Think of the array as a directed graph where edges represent valid jumps.
- From index `i`, forward jumps go only to smaller values; backward jumps go only to larger values.
- The maximum reachable value from `i` is the maximum value in the connected component reachable under these jump rules.
- You can find connected ranges by looking at prefix maximums and suffix minimums, a cut happens where all values to the left are <= all values to the right.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxValue(vector<int>& nums) {
        
    }
};
```

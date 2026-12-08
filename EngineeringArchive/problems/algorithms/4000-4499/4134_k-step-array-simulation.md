---
id: "4134"
slug: "k-step-array-simulation"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 66.70311645708037
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-step-array-simulation/"
leetcode_com_url: "https://leetcode.com/problems/k-step-array-simulation/"
---

# 4134. K 步数组模拟 / K-Step Array Simulation

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

初始时，`updated` 是 `nums` 的一个副本。

每一步都根据 `nums` 修改 `updated`。对于每个下标 `i`，分别应用以下规则：

- 如果 `i > 0` 且 `nums[i] > nums[i - 1]`，则将 `updated[i]` 加 1。
- 如果 `i < n - 1` 且 `nums[i] <= nums[i + 1]`，则将 `updated[i]` 减 1。

所有更新都 **同时** 进行，每一处的变化都仅根据当前数组 `nums` 中的值确定。

计算出当前步骤的 `updated` 数组后，令 `nums = updated`，供下一步使用。

返回 **恰好** 执行 `k` 步后的 `nums`。

**示例 1：**

**输入：** nums = \[3,1,2,4,2\], k = 1

**输出：** \[3,0,2,5,2\]

**解释：**

初始时，`updated = nums = [3, 1, 2, 4, 2]`。第 1 步的更新如下：

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | 变化量 | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 3 | 无左侧相邻元素 | False | 0 | 3 |
| 1 | 1 | False | True | -1 | 0 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 4 | True | False | +1 | 5 |
| 4 | 2 | False | 无右侧相邻元素 | 0 | 2 |

第 1 步结束后，`nums = updated = [3, 0, 2, 5, 2]`。由于 `k = 1`，返回 `[3, 0, 2, 5, 2]`。

**示例 2：**

**输入：** nums = \[1,1,2,2\], k = 2

**输出：** \[-1,-1,2,2\]

**解释：**

初始时，`updated = nums = [1, 1, 2, 2]`。第 1 步的更新如下：

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | 变化量 | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 无左侧相邻元素 | True | -1 | 0 |
| 1 | 1 | False | True | -1 | 0 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 2 | False | 无右侧相邻元素 | 0 | 2 |

第 1 步结束后，`nums = updated = [0, 0, 2, 2]`。第 2 步的更新如下：

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | 变化量 | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 无左侧相邻元素 | True | -1 | -1 |
| 1 | 0 | False | True | -1 | -1 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 2 | False | 无右侧相邻元素 | 0 | 2 |

第 2 步结束后，`nums = updated = [-1, -1, 2, 2]`。由于 `k = 2`，返回 `[-1, -1, 2, 2]`。

**提示：**

- `2 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

Initially, `updated` is a copy of `nums`.

In each step, `updated` is modified using `nums`. For each index `i`, independently apply the following rules:

- If `i > 0` and `nums[i] > nums[i - 1]`, increment `updated[i]` by 1.
- If `i < n - 1` and `nums[i] <= nums[i + 1]`, decrement `updated[i]` by 1.

All updates are performed **simultaneously**, using only the values from the current array `nums` to determine the changes.

After computing the `updated` array for the current step, set `nums = updated` for the next step.

Return `nums` after **exactly** `k` steps.

**Example 1:**

**Input:** nums = \[3,1,2,4,2\], k = 1

**Output:** \[3,0,2,5,2\]

**Explanation:**

Initially, `updated = nums = [3, 1, 2, 4, 2]`. The Step 1 updates are as follows:

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | Change | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 3 | No left neighbor | False | 0 | 3 |
| 1 | 1 | False | True | -1 | 0 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 4 | True | False | +1 | 5 |
| 4 | 2 | False | No right neighbor | 0 | 2 |

After Step 1, `nums = updated = [3, 0, 2, 5, 2]`. Since `k = 1`, we return `[3, 0, 2, 5, 2]`.

**Example 2:**

**Input:** nums = \[1,1,2,2\], k = 2

**Output:** \[-1,-1,2,2\]

**Explanation:**

Initially, `updated = nums = [1, 1, 2, 2]`. The Step 1 updates are as follows:

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | Change | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | No left neighbor | True | -1 | 0 |
| 1 | 1 | False | True | -1 | 0 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 2 | False | No right neighbor | 0 | 2 |

After Step 1, `nums = updated = [0, 0, 2, 2]`. The Step 2 updates are as follows:

| i | nums\[i\] | nums\[i\] > nums\[i - 1\] | nums\[i\] <= nums\[i + 1\] | Change | updated\[i\] |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | No left neighbor | True | -1 | -1 |
| 1 | 0 | False | True | -1 | -1 |
| 2 | 2 | True | True | (+1) + (-1) = 0 | 2 |
| 3 | 2 | False | No right neighbor | 0 | 2 |

After Step 2, `nums = updated = [-1, -1, 2, 2]`. Since `k = 2`, we return `[-1, -1, 2, 2]`.

**Constraints:**

- `2 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## Hints

- The constraints allow you to simulate all k steps directly.
- For each step, copy nums into updated. Check both conditions independently using nums, and apply their changes to updated.
- Replace nums with updated only after processing every index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> simulateArray(vector<int>& nums, int k) {
        
    }
};
```

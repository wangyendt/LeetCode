---
id: "3810"
slug: "minimum-operations-to-reach-target-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 80.09751773049645
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-reach-target-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-reach-target-array/"
---

# 3810. 变成目标数组的最少操作次数 / Minimum Operations to Reach Target Array

## 中文题目

给你两个长度为 `n` 的整数数组 `nums` 和 `target`，其中 `nums[i]` 是下标 `i` 处的当前值，而 `target[i]` 是下标 `i` 处的期望值。

你可以执行以下操作任意次数（包括零次）：

- 选择一个整数值 `x`
- 找到所有 **极大连续段**，使得 `nums[i] == x`（如果一个段在保持所有值等于 `x` 的情况下无法向左或向右延伸，则该段是 **极大** 的）
- 对于每个这样的段 `[l, r]`，**同时** 进行更新：

  - `nums[l] = target[l], nums[l + 1] = target[l + 1], ..., nums[r] = target[r]`

返回使 `nums` 等于 `target` 所需的 **最小** 操作次数。

**示例 1：**

**输入：** nums = \[1,2,3\], target = \[2,1,3\]

**输出：** 2

**解释：**

- 选择 `x = 1`：极大段 `[0, 0]` 被更新 -> nums 变为 `[2, 2, 3]`
- 选择 `x = 2`：极大段 `[0, 1]` 被更新（`nums[0]` 保持为 2，`nums[1]` 变为 1） -> `nums` 变为 `[2, 1, 3]`
- 因此，将 `nums` 转换为 `target` 需要 2 次操作。

**示例 2：**

**输入：** nums = \[4,1,4\], target = \[5,1,4\]

**输出：** 1

**解释：**

- 选择 `x = 4`：极大段 `[0, 0]` 和 `[2, 2]` 被更新（`nums[2]` 保持为 4） -> `nums` 变为 `[5, 1, 4]`
- 因此，将 `nums` 转换为 `target` 需要 1 次操作。

**示例 3：**

**输入：** nums = \[7,3,7\], target = \[5,5,9\]

**输出：** 2

**解释：**

- 选择 `x = 7`：极大段 `[0, 0]` 和 `[2, 2]` 被更新 -> `nums` 变为 `[5, 3, 9]`
- 选择 `x = 3`：极大段 `[1, 1]` 被更新 -> `nums` 变为 `[5, 5, 9]`
- 因此，将 `nums` 转换为 `target` 需要 2 次操作。

**提示：**

- `1 <= n == nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 105`

## English Statement

You are given two integer arrays `nums` and `target`, each of length `n`, where `nums[i]` is the current value at index `i` and `target[i]` is the desired value at index `i`.

You may perform the following operation any number of times (including zero):

- Choose an integer value `x`
- Find all **maximal contiguous segments** where `nums[i] == x` (a segment is **maximal** if it cannot be extended to the left or right while keeping all values equal to `x`)
- For each such segment `[l, r]`, update **simultaneously**:

  - `nums[l] = target[l], nums[l + 1] = target[l + 1], ..., nums[r] = target[r]`

Return the **minimum** number of operations required to make `nums` equal to `target`.

**Example 1:**

**Input:** nums = \[1,2,3\], target = \[2,1,3\]

**Output:** 2

**Explanation:**​​​​​​​

- Choose `x = 1`: maximal segment `[0, 0]` updated -> nums becomes `[2, 2, 3]`
- Choose `x = 2`: maximal segment `[0, 1]` updated (`nums[0]` stays 2, `nums[1]` becomes 1) -> `nums` becomes `[2, 1, 3]`
- Thus, 2 operations are required to convert `nums` to `target`.​​​​​​​​​​​​​​

**Example 2:**

**Input:** nums = \[4,1,4\], target = \[5,1,4\]

**Output:** 1

**Explanation:**

- Choose `x = 4`: maximal segments `[0, 0]` and `[2, 2]` updated (`nums[2]` stays 4) -> `nums` becomes `[5, 1, 4]`
- Thus, 1 operation is required to convert `nums` to `target`.

**Example 3:**

**Input:** nums = \[7,3,7\], target = \[5,5,9\]

**Output:** 2

**Explanation:**

- Choose `x = 7`: maximal segments `[0, 0]` and `[2, 2]` updated -> `nums` becomes `[5, 3, 9]`
- Choose `x = 3`: maximal segment `[1, 1]` updated -> `nums` becomes `[5, 5, 9]`
- Thus, 2 operations are required to convert `nums` to `target`.

**Constraints:**

- `1 <= n == nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 105`

## Hints

- Find all positions where `nums[i] != target[i]`.
- The answer is the number of distinct values in `nums` among those positions.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], target: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, vector<int>& target) {
        
    }
};
```

---
id: "3724"
slug: "minimum-operations-to-transform-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 54.112554112554115
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-transform-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-transform-array/"
---

# 3724. 转换数组的最少操作次数 / Minimum Operations to Transform Array

## 中文题目

给你两个整数数组，第一个数组 `nums1` 长度为 `n`，以及第二个数组 `nums2` 长度为 `n + 1`。

你的目标是使用 **最少** 的操作次数将 `nums1` 转换为 `nums2`。

你可以执行以下操作 **任意** 次，每次选择一个下标 `i`：

- 将 `nums1[i]` **增加** 1。
- 将 `nums1[i]` **减少** 1。
- 将 `nums1[i]` **追加** 到数组的 **末尾** 。

返回将 `nums1` 转换为 `nums2` 所需的 **最少** 操作次数。

**示例 1:**

**输入:** nums1 = \[2,8\], nums2 = \[1,7,3\]

**输出:** 4

**解释:**

| 步骤 | `i` | 操作 | `nums1[i]` | 更新后的 `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 0 | 追加 | - | \[2, 8, 2\] |
| 2 | 0 | 减少 | 减少到 1 | \[1, 8, 2\] |
| 3 | 1 | 减少 | 减少到 7 | \[1, 7, 2\] |
| 4 | 2 | 增加 | 增加到 3 | \[1, 7, 3\] |

因此，经过 4 次操作后，`nums1` 转换为 `nums2`。

**示例 2:**

**输入:** nums1 = \[1,3,6\], nums2 = \[2,4,5,3\]

**输出:** 4

**解释:**

| 步骤 | `i` | 操作 | `nums1[i]` | 更新后的 `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 1 | 追加 | - | \[1, 3, 6, 3\] |
| 2 | 0 | 增加 | 增加到 2 | \[2, 3, 6, 3\] |
| 3 | 1 | 增加 | 增加到 4 | \[2, 4, 6, 3\] |
| 4 | 2 | 减少 | 减少到 5 | \[2, 4, 5, 3\] |

因此，经过 4 次操作后，`nums1` 转换为 `nums2`。

**示例 3:**

**输入:** nums1 = \[2\], nums2 = \[3,4\]

**输出:** 3

**解释:**

| 步骤 | `i` | 操作 | `nums1[i]` | 更新后的 `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 0 | 增加 | 增加到 3 | \[3\] |
| 2 | 0 | 追加 | - | \[3, 3\] |
| 3 | 1 | 增加 | 增加到 4 | \[3, 4\] |

因此，经过 3 次操作后，`nums1` 转换为 `nums2`。

**提示:**

- `1 <= n == nums1.length <= 105`
- `nums2.length == n + 1`
- `1 <= nums1[i], nums2[i] <= 105`

## English Statement

You are given two integer arrays `nums1` of length `n` and `nums2` of length `n + 1`.

You want to transform `nums1` into `nums2` using the **minimum** number of operations.

You may perform the following operations **any** number of times, each time choosing an index `i`:

- **Increase** `nums1[i]` by 1.
- **Decrease** `nums1[i]` by 1.
- **Append** `nums1[i]` to the **end** of the array.

Return the **minimum** number of operations required to transform `nums1` into `nums2`.

**Example 1:**

**Input:** nums1 = \[2,8\], nums2 = \[1,7,3\]

**Output:** 4

**Explanation:**

| Step | `i` | Operation | `nums1[i]` | Updated `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 0 | Append | - | \[2, 8, 2\] |
| 2 | 0 | Decrement | Decreases to 1 | \[1, 8, 2\] |
| 3 | 1 | Decrement | Decreases to 7 | \[1, 7, 2\] |
| 4 | 2 | Increment | Increases to 3 | \[1, 7, 3\] |

Thus, after 4 operations `nums1` is transformed into `nums2`.

**Example 2:**

**Input:** nums1 = \[1,3,6\], nums2 = \[2,4,5,3\]

**Output:** 4

**Explanation:**

| Step | `i` | Operation | `nums1[i]` | Updated `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 1 | Append | - | \[1, 3, 6, 3\] |
| 2 | 0 | Increment | Increases to 2 | \[2, 3, 6, 3\] |
| 3 | 1 | Increment | Increases to 4 | \[2, 4, 6, 3\] |
| 4 | 2 | Decrement | Decreases to 5 | \[2, 4, 5, 3\] |

Thus, after 4 operations `nums1` is transformed into `nums2`.

**Example 3:**

**Input:** nums1 = \[2\], nums2 = \[3,4\]

**Output:** 3

**Explanation:**

| Step | `i` | Operation | `nums1[i]` | Updated `nums1` |
| --- | --- | --- | --- | --- |
| 1 | 0 | Increment | Increases to 3 | \[3\] |
| 2 | 0 | Append | - | \[3, 3\] |
| 3 | 1 | Increment | Increases to 4 | \[3, 4\] |

Thus, after 3 operations `nums1` is transformed into `nums2`.

**Constraints:**

- `1 <= n == nums1.length <= 105`
- `nums2.length == n + 1`
- `1 <= nums1[i], nums2[i] <= 105`

## Hints

- Notice that `nums2` has exactly one extra element compared to `nums1`. That extra element must be produced by an append operation.
- Suppose we choose index `j` in `nums1` to append. Then `nums1[j]` must eventually become both `nums2[j]` and `nums2.back()`.
- The cost for index `j` is: adjust `nums1[j]` so that one copy matches `nums2[j]` and the appended copy matches `nums2.back()`.
- For each `j`, compute this adjustment cost, add the cost of transforming all other positions, and take the minimum.
- Use prefix sums.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```

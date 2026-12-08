---
id: "4033"
slug: "valid-k-unique-subarrays-i"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","binary-indexed-tree","segment-tree","array","hash-table","prefix-sum","sliding-window","hash-function"]
ac_rate: 56.41237113402062
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-k-unique-subarrays-i/"
leetcode_com_url: "https://leetcode.com/problems/valid-k-unique-subarrays-i/"
---

# 4033. 有效 K 个不同元素子数组 I / Valid K-Unique Subarrays I

## 中文题目

给定一个整数数组 `nums` 和一个整数 `k`。

同时给定一个二维整数数组 `queries`，其中 `queries[i] = [li, ri]` 表示子数组 `nums[li..ri]`。

对于每个查询，如果子数组 `nums[li..ri]` 满足以下条件，则认为该 **子数组** 是 **有效的**：

- 它 **恰好** 包含 `k` 个 **不同** 的数字，并且
- 子数组中每个数字出现的 **频率** 都是 **偶数**。

返回一个布尔数组 `ans`，其中如果 `nums[li..ri]` 是 **有效的**，则 `ans[i]` 为 `true`，否则为 `false`。

**示例 1：**

**输入：** nums = \[1,2,2,1\], k = 2, queries = \[\[0,1\],\[0,3\],\[1,2\]\]

**输出：** \[false,true,false\]

**解释：**

| `i` | `[li, ri]` | 子数组 | 不同的数字 | 频率 | 有效性检查 |
| --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1\] | \[1, 2\] | {1, 2} → 2 | {1: 1, 2: 1} | `false`：元素出现的次数不是偶数。 |
| 1 | \[0, 3\] | \[1, 2, 2, 1\] | {1, 2} → 2 | {1: 2, 2: 2} | `true`：恰好有 `k = 2` 个不同的元素，并且所有元素出现的次数都是偶数。 |
| 2 | \[1, 2\] | \[2, 2\] | {2} → 1 | {2: 2} | `false`：不同元素的数量小于 `k = 2`。 |

因此，`ans = [false, true, false]`。

**示例 2：**

**输入：** nums = \[3,3,3\], k = 1, queries = \[\[1,2\],\[0,2\]\]

**输出：** \[true,false\]

**解释：**

| `i` | `[li, ri]` | 子数组 | 不同的数字 | 频率 | 有效性检查 |
| --- | --- | --- | --- | --- | --- |
| 0 | \[1, 2\] | \[3, 3\] | {3} → 1 | {3: 2} | `true`：恰好有 `k = 1` 个不同的元素，并且该元素出现的次数为偶数。 |
| 1 | \[0, 2\] | \[3, 3, 3\] | {3} → 1 | {3: 3} | `false`：数字 3 出现的次数不是偶数。 |

因此，`ans = [true, false]`。

**提示：**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= n`
- `1 <= queries.length <= 105`
- `queries[i] == [li, ri]`
- `0 <= li < ri <= n - 1`

## English Statement

You are given an integer array `nums` and an integer `k`.

You are also given a 2D integer array `queries`, where `queries[i] = [li, ri]` represents the **subarray** `nums[li..ri]`.

For each query, the **subarray** `nums[li..ri]` is considered **valid** if:

- It contains **exactly** `k` **distinct** numbers, and
- The **frequency** of every number in the **subarray** is **even**.

Return a boolean array `ans`, where `ans[i]` is `true` if `nums[li..ri]` is **valid**, and `false` otherwise.

**Example 1:**

**Input:** nums = \[1,2,2,1\], k = 2, queries = \[\[0,1\],\[0,3\],\[1,2\]\]

**Output:** \[false,true,false\]

**Explanation:**

| `i` | `[li, ri]` | Subarray | Unique numbers | Frequency | Validity check |
| --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1\] | \[1, 2\] | {1, 2} → 2 | {1: 1, 2: 1} | `false`: Element counts are not even. |
| 1 | \[0, 3\] | \[1, 2, 2, 1\] | {1, 2} → 2 | {1: 2, 2: 2} | `true`: Exactly `k = 2` distinct elements, all appear an even number of times. |
| 2 | \[1, 2\] | \[2, 2\] | {2} → 1 | {2: 2} | `false`: Number of distinct elements is less than `k = 2`. |

Thus, `ans = [false, true, false]`.

**Example 2:**

**Input:** nums = \[3,3,3\], k = 1, queries = \[\[1,2\],\[0,2\]\]

**Output:** \[true,false\]

**Explanation:**

| `i` | `[li, ri]` | Subarray | Unique numbers | Frequency | Validity check |
| --- | --- | --- | --- | --- | --- |
| 0 | \[1, 2\] | \[3, 3\] | {3} → 1 | {3: 2} | `true`: Exactly `k = 1` distinct element, appears an even number of times. |
| 1 | \[0, 2\] | \[3, 3, 3\] | {3} → 1 | {3: 3} | `false`: 3 does not appear an even number of times. |

Thus, `ans = [true, false]`.

**Constraints:**

- `2 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= n`
- `1 <= queries.length <= 105`
- `queries[i] == [li, ri]`
- `0 <= li < ri <= n - 1`

## Hints

- Process the queries offline using Mo’s algorithm so that the current subarray can be adjusted one element at a time.
- Maintain both the number of distinct values and the number of values having an odd frequency. A query is valid exactly when these quantities are `k` and 0, respectively.

## Similar Questions

- [有效 K 个不同元素子数组 II](https://leetcode.cn/problems/valid-k-unique-subarrays-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def validSubarrays(self, nums: list[int], k: int, queries: list[list[int]]) -> list[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> validSubarrays(vector<int>& nums, int k, vector<vector<int>>& queries) {
        
    }
};
```

---
id: "3911"
slug: "k-th-smallest-remaining-even-integer-in-subarray-queries"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 46.34365186182144
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-th-smallest-remaining-even-integer-in-subarray-queries/"
leetcode_com_url: "https://leetcode.com/problems/k-th-smallest-remaining-even-integer-in-subarray-queries/"
---

# 3911. 移除子数组元素后第 K 小偶数 / K-th Smallest Remaining Even Integer in Subarray Queries

## 中文题目

给你一个整数数组 `nums`，其中 `nums` 是 **严格递增** 的。

另给你一个二维整数数组 `queries`，其中 `queries[i] = [li, ri, ki]`。

对于每个查询 `[li, ri, ki]`：

- 考虑 **子数组** `nums[li..ri]`
- 从 **无限** 的所有 **正偶数** 序列中：`2, 4, 6, 8, 10, 12, 14, ...`
- **移除** 所有出现在 **子数组** `nums[li..ri]` 中的元素。
- 找到移除后序列中剩余的第 `ki` 个 **最小整数**。

返回一个整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的结果。

**子数组** 是数组中连续的 **非空** 元素序列。

如果数组中的每个元素都 **严格大于** 它的 **前一个** 元素（如果存在），则称该数组是 **严格递增** 的。

**示例 1：**

**输入：** nums = \[1,4,7\], queries = \[\[0,2,1\],\[1,1,2\],\[0,0,3\]\]

**输出：** \[2,6,6\]

**解释：**

| `i` | `queries[i]` | `nums[li..ri]` | 移除的<br> 偶数 | 剩余的<br> 偶数 | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 2, 1\] | \[1, 4, 7\] | \[4\] | 2, 6, 8, ... | 1 | 2 |
| 1 | \[1, 1, 2\] | \[4\] | \[4\] | 2, 6, 8, ... | 2 | 6 |
| 2 | \[0, 0, 3\] | \[1\] | \[\] | 2, 4, 6, ... | 3 | 6 |

因此，`ans = [2, 6, 6]`。

**示例 2：**

**输入：** nums = \[2,5,8\], queries = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\]

**输出：** \[6,2,12\]

**解释：**

| `i` | `queries[i]` | `nums[li..ri]` | 移除的<br> 偶数 | 剩余的<br> 偶数 | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1, 2\] | \[2, 5\] | \[2\] | 4, 6, 8, ... | 2 | 6 |
| 1 | \[1, 2, 1\] | \[5, 8\] | \[8\] | 2, 4, 6, ... | 1 | 2 |
| 2 | \[0, 2, 4\] | \[2, 5, 8\] | \[2, 8\] | 4, 6, 10, 12, ... | 4 | 12 |

因此，`ans = [6, 2, 12]`。

**示例 3：**

**输入：** nums = \[3,6\], queries = \[\[0,1,1\],\[1,1,3\]\]

**输出：** \[2,8\]

**解释：**

| `i` | `queries[i]` | `nums[li..ri]` | 移除的<br> 偶数 | 剩余的<br> 偶数 | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1, 1\] | \[3, 6\] | \[6\] | 2, 4, 8, ... | 1 | 2 |
| 1 | \[1, 1, 3\] | \[6\] | \[6\] | 2, 4, 8, ... | 3 | 8 |

因此，`ans = [2, 8]`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 是严格递增的
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri, ki]`
- `0 <= li <= ri < nums.length`
- `1 <= ki <= 109`

## English Statement

You are given an integer array `nums` where `nums` is **strictly increasing**.

You are also given a 2D integer array `queries`, where `queries[i] = [li, ri, ki]`.

For each query `[li, ri, ki]`:

- Consider the **subarray** `nums[li..ri]`
- From the **infinite** sequence of all **positive even integers**: `2, 4, 6, 8, 10, 12, 14, ...`
- **Remove** all elements that appear in the **subarray** `nums[li..ri]`.
- Find the `kith` **smallest integer** remaining in the sequence after the removals.

Return an integer array `ans`, where `ans[i]` is the result for the `ith` query.

**Example 1:**

**Input:** nums = \[1,4,7\], queries = \[\[0,2,1\],\[1,1,2\],\[0,0,3\]\]

**Output:** \[2,6,6\]

**Explanation:**

| `i` | `queries[i]` | `nums[li..ri]` | Removed<br> Evens | Remaining<br> Evens | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 2, 1\] | \[1, 4, 7\] | \[4\] | 2, 6, 8, ... | 1 | 2 |
| 1 | \[1, 1, 2\] | \[4\] | \[4\] | 2, 6, 8, ... | 2 | 6 |
| 2 | \[0, 0, 3\] | \[1\] | \[\] | 2, 4, 6, ... | 3 | 6 |

Thus, `ans = [2, 6, 6]`.

**Example 2:**

**Input:** nums = \[2,5,8\], queries = \[\[0,1,2\],\[1,2,1\],\[0,2,4\]\]

**Output:** \[6,2,12\]

**Explanation:**

| `i` | `queries[i]` | `nums[li..ri]` | Removed<br> Evens | Remaining<br> Evens | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1, 2\] | \[2, 5\] | \[2\] | 4, 6, 8, ... | 2 | 6 |
| 1 | \[1, 2, 1\] | \[5, 8\] | \[8\] | 2, 4, 6, ... | 1 | 2 |
| 2 | \[0, 2, 4\] | \[2, 5, 8\] | \[2, 8\] | 4, 6, 10, 12, ... | 4 | 12 |

Thus, `ans = [6, 2, 12]`.

**Example 3:**

**Input:** nums = \[3,6\], queries = \[\[0,1,1\],\[1,1,3\]\]

**Output:** \[2,8\]

**Explanation:**

| `i` | `queries[i]` | `nums[li..ri]` | Removed<br> Evens | Remaining<br> Evens | `ki` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1, 1\] | \[3, 6\] | \[6\] | 2, 4, 8, ... | 1 | 2 |
| 1 | \[1, 1, 3\] | \[6\] | \[6\] | 2, 4, 8, ... | 3 | 8 |

Thus, `ans = [2, 8]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` is strictly increasing
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri, ki]`
- `0 <= li <= ri < nums.length`
- `1 <= ki <= 109`​​​​​​​

## Hints

- Binary search on the answer
- For each query, since `nums` is strictly increasing, you can find the count of even integers in the range
- Subtract the count of even integers in the range from the current number you are checking in the binary search, and check whether, after removing the remaining numbers, this becomes the `k`-th

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def kthRemainingInteger(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> kthRemainingInteger(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```

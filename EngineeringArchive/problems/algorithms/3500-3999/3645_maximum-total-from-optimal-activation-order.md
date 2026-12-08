---
id: "3645"
slug: "maximum-total-from-optimal-activation-order"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","sorting","heap-priority-queue"]
ac_rate: 55.019029495718364
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-from-optimal-activation-order/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-from-optimal-activation-order/"
---

# 3645. 最优激活顺序得到的最大总和 / Maximum Total from Optimal Activation Order

## 中文题目

给你两个长度为 `n` 的整数数组 `value` 和 `limit`。

初始时，所有元素都是 **非活跃** 的。你可以按任意顺序激活它们。

- 要激活一个非活跃元素 `i`，**当前** 活跃元素的数量必须 **严格小于** `limit[i]`。
- 当你激活元素 `i` 时，它的 `value[i]` 会被加到 **总和** 中（即所有进行过激活操作的元素 `value[i]` 之和）。
- 每次激活后，如果 **当前** 活跃元素的数量变为 `x`，那么 **所有** 满足 `limit[j] <= x` 的元素 `j` 都会永久变为非活跃状态，即使它们已经处于活跃状态。

返回通过最优选择激活顺序可以获得的 **最大总和** 。

**示例 1:**

**输入:** value = \[3,5,8\], limit = \[2,1,3\]

**输出:** 16

**解释:**

一个最优的激活顺序是:

| 步骤 | 激活的 `i` | `value[i]` | 激活 `i` 前的活跃数 | 激活 `i` 后的活跃数 | 变为非活跃的 `j` | 非活跃元素 | 总和 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 5 | 0 | 1 | `j = 1` 因为 `limit[1] = 1` | \[1\] | 5 |
| 2 | 0 | 3 | 0 | 1 | - | \[1\] | 8 |
| 3 | 2 | 8 | 1 | 2 | `j = 0` 因为 `limit[0] = 2` | \[0, 1\] | 16 |

因此，可能的最大总和是 16。

**示例 2:**

**输入:** value = \[4,2,6\], limit = \[1,1,1\]

**输出:** 6

**解释:**

一个最优的激活顺序是:

| 步骤 | 激活的 `i` | `value[i]` | 激活 `i` 前的活跃数 | 激活 `i` 后的活跃数 | 变为非活跃的 `j` | 非活跃元素 | 总和 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 6 | 0 | 1 | `j = 0, 1, 2` 因为 `limit[j] = 1` | \[0, 1, 2\] | 6 |

因此，可能的最大总和是 6。

**示例 3:**

**输入:** value = \[4,1,5,2\], limit = \[3,3,2,3\]

**输出:** 12

**解释:**

一个最优的激活顺序是:

| 步骤 | 激活的 `i` | `value[i]` | 激活 `i` 前的活跃数 | 激活 `i` 后的活跃数 | 变为非活跃的 `j` | 非活跃元素 | 总和 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 5 | 0 | 1 | - | \[ \] | 5 |
| 2 | 0 | 4 | 1 | 2 | `j = 2` 因为 `limit[2] = 2` | \[2\] | 9 |
| 3 | 1 | 1 | 1 | 2 | - | \[2\] | 10 |
| 4 | 3 | 2 | 2 | 3 | `j = 0, 1, 3` 因为 `limit[j] = 3` | \[0, 1, 2, 3\] | 12 |

因此，可能的最大总和是 12。

**提示:**

- `1 <= n == value.length == limit.length <= 105`
- `1 <= value[i] <= 105`
- `1 <= limit[i] <= n`

## English Statement

You are given two integer arrays `value` and `limit`, both of length `n`.

Initially, all elements are **inactive**. You may activate them in any order.

- To activate an inactive element at index `i`, the number of **currently** active elements must be **strictly less** than `limit[i]`.
- When you activate the element at index `i`, it adds `value[i]` to the **total** activation value (i.e., the sum of `value[i]` for all elements that have undergone activation operations).
- After each activation, if the number of **currently** active elements becomes `x`, then **all** elements `j` with `limit[j] <= x` become **permanently** inactive, even if they are already active.

Return the **maximum** **total** you can obtain by choosing the activation order optimally.

**Example 1:**

**Input:** value = \[3,5,8\], limit = \[2,1,3\]

**Output:** 16

**Explanation:**

One optimal activation order is:

| Step | Activated `i` | `value[i]` | Active Before `i` | Active After `i` | Becomes Inactive `j` | Inactive Elements | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 5 | 0 | 1 | `j = 1` as `limit[1] = 1` | \[1\] | 5 |
| 2 | 0 | 3 | 0 | 1 | - | \[1\] | 8 |
| 3 | 2 | 8 | 1 | 2 | `j = 0` as `limit[0] = 2` | \[0, 1\] | 16 |

Thus, the maximum possible total is 16.

**Example 2:**

**Input:** value = \[4,2,6\], limit = \[1,1,1\]

**Output:** 6

**Explanation:**

One optimal activation order is:

| Step | Activated `i` | `value[i]` | Active Before `i` | Active After `i` | Becomes Inactive `j` | Inactive Elements | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 6 | 0 | 1 | `j = 0, 1, 2` as `limit[j] = 1` | \[0, 1, 2\] | 6 |

Thus, the maximum possible total is 6.

**Example 3:**

**Input:** value = \[4,1,5,2\], limit = \[3,3,2,3\]

**Output:** 12

**Explanation:**

One optimal activation order is:​​​​​​​**​​​​​​​**

| Step | Activated `i` | `value[i]` | Active Before `i` | Active After `i` | Becomes Inactive `j` | Inactive Elements | Total |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2 | 5 | 0 | 1 | - | \[ \] | 5 |
| 2 | 0 | 4 | 1 | 2 | `j = 2` as `limit[2] = 2` | \[2\] | 9 |
| 3 | 1 | 1 | 1 | 2 | - | \[2\] | 10 |
| 4 | 3 | 2 | 2 | 3 | `j = 0, 1, 3` as `limit[j] = 3` | \[0, 1, 2, 3\] | 12 |

Thus, the maximum possible total is 12.

**Constraints:**

- `1 <= n == value.length == limit.length <= 105`
- `1 <= value[i] <= 105`​​​​​​​
- `1 <= limit[i] <= n`

## Hints

- Group the items by their `limit` values, as decisions for each `limit` are independent.
- For a group with `limit = j` and `m` items, its contribution is the sum of the top `min(j, m)` values.
- To extract each group's top values, use a min-heap of capacity `j`: push each `value[i]`, and whenever the heap size exceeds `j`, pop the smallest.
- After processing a group's heap, sum its elements and add to the overall total; repeat for all groups in any order.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxTotal(self, value: List[int], limit: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxTotal(vector<int>& value, vector<int>& limit) {
        
    }
};
```

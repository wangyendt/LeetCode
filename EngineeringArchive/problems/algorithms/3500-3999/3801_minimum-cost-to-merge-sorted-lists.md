---
id: "3801"
slug: "minimum-cost-to-merge-sorted-lists"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","two-pointers","binary-search","dynamic-programming"]
ac_rate: 58.668373879641486
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-merge-sorted-lists/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-merge-sorted-lists/"
---

# 3801. 合并有序列表的最小成本 / Minimum Cost to Merge Sorted Lists

## 中文题目

给你一个二维整数数组 `lists`，其中每个 `lists[i]` 是一个按照 **非递减顺序** 排序的非空整数数组。

你可以 **重复** 选择两个列表 `a = lists[i]` 和 `b = lists[j]`（`i != j`），并将它们合并。合并 `a` 和 `b` 的 **成本** 为：

`len(a) + len(b) + abs(median(a) - median(b))`，其中 `len` 和 `median` 分别表示列表的长度和中位数。

合并 `a` 和 `b` 后，从 `lists` 中移除 `a` 和 `b`，并将新的合并后 **有序列表**（元素按从小到大排列）插入到 `lists` 中的 **任意** 位置。重复此过程直到只剩下 **一个** 列表。

返回将所有列表合并为一个有序列表所需的 **最小总成本**。

数组的 **中位数** 是指排序后位于中间的元素。如果数组元素数量为偶数，则取左侧中间元素。

**示例 1：**

**输入:** lists = \[\[1,3,5\],\[2,4\],\[6,7,8\]\]

**输出:** 18

**解释:**

合并 `a = [1, 3, 5]` 和 `b = [2, 4]`：

- `len(a) = 3`，`len(b) = 2`
- `median(a) = 3`，`median(b) = 2`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 2 + abs(3 - 2) = 6`

此时 `lists` 变为 `[[1, 2, 3, 4, 5], [6, 7, 8]]`。

合并 `a = [1, 2, 3, 4, 5]` 和 `b = [6, 7, 8]`：

- `len(a) = 5`，`len(b) = 3`
- `median(a) = 3`，`median(b) = 7`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 5 + 3 + abs(3 - 7) = 12`

此时 `lists` 变为 `[[1, 2, 3, 4, 5, 6, 7, 8]]`，总成本为 `6 + 12 = 18`。

**示例 2：**

**输入:** lists = \[\[1,1,5\],\[1,4,7,8\]\]

**输出:** 10

**解释:**

合并 `a = [1, 1, 5]` 和 `b = [1, 4, 7, 8]`：

- `len(a) = 3`，`len(b) = 4`
- `median(a) = 1`，`median(b) = 4`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 4 + abs(1 - 4) = 10`

此时 `lists` 变为 `[[1, 1, 1, 4, 5, 7, 8]]`，总成本为 10。

**示例 3：**

**输入:** lists = \[\[1\],\[3\]\]

**输出:** 4

**解释:**

合并 `a = [1]` 和 `b = [3]`：

- `len(a) = 1`，`len(b) = 1`
- `median(a) = 1`，`median(b) = 3`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 3) = 4`

此时 `lists` 变为 `[[1, 3]]`，总成本为 4。

**示例 4：**

**输入:** lists = \[\[1\],\[1\]\]

**输出:** 2

**解释:**

总成本为 `len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 1) = 2`。

**提示：**

- `2 <= lists.length <= 12`
- `1 <= lists[i].length <= 500`
- `-109 <= lists[i][j] <= 109`
- `lists[i]` 按照非递减顺序排序。
- `lists[i].length` 的总和不超过 2000。

## English Statement

You are given a 2D integer array `lists`, where each `lists[i]` is a non-empty array of integers **sorted** in **non-decreasing** order.

You may **repeatedly** choose two lists `a = lists[i]` and `b = lists[j]`, where `i != j`, and merge them. The **cost** to merge `a` and `b` is:

`len(a) + len(b) + abs(median(a) - median(b))`, where `len` and `median` denote the list length and median, respectively.

After merging `a` and `b`, remove both `a` and `b` from `lists` and insert the new merged **sorted list** in **any** position. Repeat merges until only **one** list remains.

Return an integer denoting the **minimum total cost** required to merge all lists into one single sorted list.

The **median** of an array is the middle element after sorting it in non-decreasing order. If the array has an even number of elements, the median is the left middle element.

**Example 1:**

**Input:** lists = \[\[1,3,5\],\[2,4\],\[6,7,8\]\]

**Output:** 18

**Explanation:**

Merge `a = [1, 3, 5]` and `b = [2, 4]`:

- `len(a) = 3` and `len(b) = 2`
- `median(a) = 3` and `median(b) = 2`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 2 + abs(3 - 2) = 6`

So `lists` becomes `[[1, 2, 3, 4, 5], [6, 7, 8]]`.

Merge `a = [1, 2, 3, 4, 5]` and `b = [6, 7, 8]`:

- `len(a) = 5` and `len(b) = 3`
- `median(a) = 3` and `median(b) = 7`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 5 + 3 + abs(3 - 7) = 12`

So `lists` becomes `[[1, 2, 3, 4, 5, 6, 7, 8]]`, and total cost is `6 + 12 = 18`.

**Example 2:**

**Input:** lists = \[\[1,1,5\],\[1,4,7,8\]\]

**Output:** 10

**Explanation:**

Merge `a = [1, 1, 5]` and `b = [1, 4, 7, 8]`:

- `len(a) = 3` and `len(b) = 4`
- `median(a) = 1` and `median(b) = 4`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 3 + 4 + abs(1 - 4) = 10`

So `lists` becomes `[[1, 1, 1, 4, 5, 7, 8]]`, and total cost is 10.

**Example 3:**

**Input:** lists = \[\[1\],\[3\]\]

**Output:** 4

**Explanation:**

Merge `a = [1]` and `b = [3]`:

- `len(a) = 1` and `len(b) = 1`
- `median(a) = 1` and `median(b) = 3`
- `cost = len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 3) = 4`

So `lists` becomes `[[1, 3]]`, and total cost is 4.

**Example 4:**

**Input:** lists = \[\[1\],\[1\]\]

**Output:** 2

**Explanation:**

The total cost is `len(a) + len(b) + abs(median(a) - median(b)) = 1 + 1 + abs(1 - 1) = 2`.

**Constraints:**

- `2 <= lists.length <= 12`
- `1 <= lists[i].length <= 500`
- `-109 <= lists[i][j] <= 109`
- `lists[i]` is sorted in non-decreasing order.
- The **sum** of `lists[i].length` will not exceed 2000.

## Hints

- Use dynamic programming and bitmasks
- Precompute the medians for every mask
- Let `dp[mask]` represent the minimum cost to merge all lists in `mask`
- `dp[mask] = min(dp[s] + dp[mask ^ s] + cost(s, mask ^ s))`, where `s` and `mask ^ s` are nonempty disjoint submasks whose union is `mask`
- Use the precomputed medians to compute costs efficiently

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMergeCost(self, lists: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minMergeCost(vector<vector<int>>& lists) {
        
    }
};
```

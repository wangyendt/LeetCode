---
id: "3919"
slug: "minimum-cost-to-move-between-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","prefix-sum"]
ac_rate: 55.26470588235294
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-move-between-indices/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-move-between-indices/"
---

# 3919. 在下标间移动的最小代价 / Minimum Cost to Move Between Indices

## 中文题目

给你一个整数数组 `nums`，`nums` 是 **严格递增** 的。

对于每个下标 `x`，设 `closest(x)` 为使得 `abs(nums[x] - nums[y])` **最小化** 的 **相邻** 下标 `y`。如果两个 **相邻** 下标的差值相同，则选择 **较小** 的下标。

从任意下标 `x` 出发，你可以通过以下两种方式移动：

- 移动到任意下标 `y`，代价为 `abs(nums[x] - nums[y])`，或者
- 移动到 `closest(x)`，代价为 1。

同时给你一个二维整数数组 `queries`，其中每个 `queries[i] = [li, ri]`。

对于每个查询，计算从下标 `li` 移动到下标 `ri` 的 **最小总代价**。

返回一个整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

两个值 `x` 和 `y` 之间的 **绝对差** 定义为 `abs(x - y)`。

**示例 1：**

**输入：** nums = \[-5,-2,3\], queries = \[\[0,2\],\[2,0\],\[1,2\]\]

**输出：** \[6,2,5\]

**解释：**​​​​​​

- 最近的下标分别是 `[1, 0, 1]`。
- 对于 `[0, 2]`，路径 `0 → 1 → 2` 包含一次从下标 0 到 1 的最近移动，代价为 1，以及一次从下标 1 到 2 的移动，代价为 `|-2 - 3| = 5`，总代价为 `1 + 5 = 6`。
- 对于 `[2, 0]`，路径 `2 → 1 → 0` 包含两次最近移动，分别从下标 2 到 1 和从下标 1 到 0，每次代价为 1，总代价为 2。
- 对于 `[1, 2]`，从下标 1 直接移动到下标 2 的代价为 `|-2 - 3| = 5`，这是最优的。

因此，`ans = [6, 2, 5]`。

**示例 2：**

**输入：** nums = \[0,2,3,9\], queries = \[\[3,0\],\[1,2\],\[2,0\]\]

**输出：** \[4,1,3\]

**解释：**

- 最近的下标分别是 `[1, 2, 1, 2]`。
- 对于 `[3, 0]`，路径 `3 → 2 → 1 → 0` 包含两次最近移动，分别从下标 3 到 2 和从 2 到 1，每次代价为 1，以及一次从 1 到 0 的移动，代价为 `|2 - 0| = 2`，总代价为 `1 + 1 + 2 = 4`。
- 对于 `[1, 2]`，从下标 1 到 2 的最近移动代价为 1。
- 对于 `[2, 0]`，路径 `2 → 1 → 0` 包含一次从下标 2 到 1 的最近移动，代价为 1，以及一次从 1 到 0 的移动，代价为 `|2 - 0| = 2`，总代价为 `1 + 2 = 3`。

因此，`ans = [4, 1, 3]`。

**提示：**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `nums` 严格递增
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`
- `0 <= li, ri < nums.length`

## English Statement

You are given an integer array `nums` where `nums` is **strictly increasing**.

For each index `x`, let `closest(x)` be the **adjacent** index `y` such that `abs(nums[x] - nums[y])` is **minimized**. If both **adjacent** indices exist and give the same difference, choose the **smaller** index.

From any index `x`, you can move in two ways:

- To any index `y` with cost `abs(nums[x] - nums[y])`, or
- To `closest(x)` with cost 1.

You are also given a 2D integer array `queries`, where each `queries[i] = [li, ri]`.

For each query, calculate the **minimum total cost** to move from index `li` to index `ri`.

Return an integer array `ans`, where `ans[i]` is the answer for the `ith` query.

The **absolute difference** between two values `x` and `y` is defined as `abs(x - y)`.

**Example 1:**

**Input:** nums = \[-5,-2,3\], queries = \[\[0,2\],\[2,0\],\[1,2\]\]

**Output:** \[6,2,5\]

**Explanation:**​​​​​​​​​​​​​​​​​​​​

- The closest indices are `[1, 0, 1]` respectively.
- For `[0, 2]`, the path `0 → 1 → 2` uses a closest move from index 0 to 1 with cost 1 and a move from index 1 to 2 with cost `|-2 - 3| = 5`, giving total `1 + 5 = 6`.
- For `[2, 0]`, the path `2 → 1 → 0` uses two closest moves from index 2 to 1 and from index 1 to 0, each with cost 1, giving total 2.
- For `[1, 2]`, the direct move from index 1 to index 2 has cost `|-2 - 3| = 5`, which is optimal.

Thus, `ans = [6, 2, 5]`.

**Example 2:**

**Input:** nums = \[0,2,3,9\], queries = \[\[3,0\],\[1,2\],\[2,0\]\]

**Output:** \[4,1,3\]

**Explanation:**

- The closest indices are `[1, 2, 1, 2]` respectively.
- For `[3, 0]`, the path `3 → 2 → 1 → 0` uses closest moves from index 3 to 2 and from 2 to 1, each with cost 1, and a move from 1 to 0 with cost `|2 - 0| = 2`, giving total `1 + 1 + 2 = 4`.
- For `[1, 2]`, the closest move from index 1 to 2 has cost 1.
- For `[2, 0]`, the path `2 → 1 → 0` uses a closest move from index 2 to 1 with cost 1 and a move from 1 to 0 with cost `|2 - 0| = 2`, giving total `1 + 2 = 3`.

Thus, `ans = [4, 1, 3]`.

**Constraints:**

- `2 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `nums` is strictly increasing
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`​​​​​​​
- `0 <= li, ri < nums.length`

## Hints

- Following `closest(x)` forms directed chains. If the chain moves toward the target index, you can consider walking along it with cost 1 per step.
- Precompute prefix sums of these costs in both directions.
- For each query, compare the cost of walking along closest edges vs making a direct jump.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minCost(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```

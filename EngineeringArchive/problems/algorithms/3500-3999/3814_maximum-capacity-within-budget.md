---
id: "3814"
slug: "maximum-capacity-within-budget"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 36.340051885851125
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-capacity-within-budget/"
leetcode_com_url: "https://leetcode.com/problems/maximum-capacity-within-budget/"
---

# 3814. 预算下的最大总容量 / Maximum Capacity Within Budget

## 中文题目

给你两个长度为 `n` 的整数数组 `costs` 和 `capacity`，其中 `costs[i]` 表示第 `i` 台机器的购买成本，`capacity[i]` 表示其性能容量。

同时，给定一个整数 `budget`。

你可以选择 **最多两台不同的机器**，使得所选机器的 **总成本** 严格小于 `budget`。

返回可以实现的 **最大总容量**。

**示例 1：**

**输入:** costs = \[4,8,5,3\], capacity = \[1,5,2,7\], budget = 8

**输出:** 8

**解释:**

- 选择两台机器，分别为 `costs[0] = 4` 和 `costs[3] = 3`。
- 总成本为 `4 + 3 = 7`，严格小于 `budget = 8`。
- 最大总容量为 `capacity[0] + capacity[3] = 1 + 7 = 8`。

**示例 2：**

**输入:** costs = \[3,5,7,4\], capacity = \[2,4,3,6\], budget = 7

**输出:** 6

**解释:**

- 选择一台机器，其 `costs[3] = 4`。
- 总成本为 4，严格小于 `budget = 7`。
- 最大总容量为 `capacity[3] = 6`。

**示例 3：**

**输入:** costs = \[2,2,2\], capacity = \[3,5,4\], budget = 5

**输出:** 9

**解释:**

- 选择两台机器，分别为 `costs[1] = 2` 和 `costs[2] = 2`。
- 总成本为 `2 + 2 = 4`，严格小于 `budget = 5`。
- 最大总容量为 `capacity[1] + capacity[2] = 5 + 4 = 9`。

**提示：**

- `1 <= n == costs.length == capacity.length <= 105`
- `1 <= costs[i], capacity[i] <= 105`
- `1 <= budget <= 2 * 105`

## English Statement

You are given two integer arrays `costs` and `capacity`, both of length `n`, where `costs[i]` represents the purchase cost of the `ith` machine and `capacity[i]` represents its performance capacity.

You are also given an integer `budget`.

You may select **at most two distinct** machines such that the **total cost** of the selected machines is **strictly less** than `budget`.

Return the **maximum** achievable total capacity of the selected machines.

**Example 1:**

**Input:** costs = \[4,8,5,3\], capacity = \[1,5,2,7\], budget = 8

**Output:** 8

**Explanation:**

- Choose two machines with `costs[0] = 4` and `costs[3] = 3`.
- The total cost is `4 + 3 = 7`, which is strictly less than `budget = 8`.
- The maximum total capacity is `capacity[0] + capacity[3] = 1 + 7 = 8`.

**Example 2:**

**Input:** costs = \[3,5,7,4\], capacity = \[2,4,3,6\], budget = 7

**Output:** 6

**Explanation:**

- Choose one machine with `costs[3] = 4`.
- The total cost is 4, which is strictly less than `budget = 7`.
- The maximum total capacity is `capacity[3] = 6`.

**Example 3:**

**Input:** costs = \[2,2,2\], capacity = \[3,5,4\], budget = 5

**Output:** 9

**Explanation:**

- Choose two machines with `costs[1] = 2` and `costs[2] = 2`.
- The total cost is `2 + 2 = 4`, which is strictly less than `budget = 5`.
- The maximum total capacity is `capacity[1] + capacity[2] = 5 + 4 = 9`.

**Constraints:**

- `1 <= n == costs.length == capacity.length <= 105`
- `1 <= costs[i], capacity[i] <= 105`
- `1 <= budget <= 2 * 105`

## Hints

- Sort machines by increasing `costs`, keeping `capacity` aligned.
- Build a prefix array where `prefMax[i]` stores the maximum `capacity` among machines with index `<= i`.
- For selecting one machine, take the maximum `capacity` among all machines with `cost < budget`.
- For selecting two machines, fix machine `i` and binary search the largest index `j < i` with `costs[j] < budget - costs[i]`.
- Update the answer with `capacity[i] + prefMax[j]` whenever such `j` exists.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxCapacity(self, costs: List[int], capacity: List[int], budget: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxCapacity(vector<int>& costs, vector<int>& capacity, int budget) {
        
    }
};
```

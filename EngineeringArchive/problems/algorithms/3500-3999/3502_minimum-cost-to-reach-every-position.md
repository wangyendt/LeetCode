---
id: "3502"
slug: "minimum-cost-to-reach-every-position"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 87.53686370047441
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-reach-every-position/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-reach-every-position/"
---

# 3502. 到达每个位置的最小费用 / Minimum Cost to Reach Every Position

## 中文题目

给你一个长度为 `n` 的整数数组 `cost` 。当前你位于位置 `n`（队伍的末尾），队伍中共有 `n + 1` 人，编号从 0 到 `n` 。

你希望在队伍中向前移动，但队伍中每个人都会收取一定的费用才能与你 **交换**位置。与编号 `i` 的人交换位置的费用为 `cost[i]` 。

你可以按照以下规则与他人交换位置：

- 如果对方在你前面，你 **必须** 支付 `cost[i]` 费用与他们交换位置。
- 如果对方在你后面，他们可以免费与你交换位置。

返回一个大小为 `n` 的数组 `answer`，其中 `answer[i]` 表示到达队伍中每个位置 `i` 所需的 **最小** 总费用。

**示例 1：**

**输入:** cost = \[5,3,4,1,3,2\]

**输出:** \[5,3,3,1,1,1\]

**解释:**

我们可以通过以下方式到达每个位置：

- `i = 0`。可以花费 5 费用与编号 0 的人交换位置。
- `i = 1`。可以花费 3 费用与编号 1 的人交换位置。
- `i = 2`。可以花费 3 费用与编号 1 的人交换位置，然后免费与编号 2 的人交换位置。
- `i = 3`。可以花费 1 费用与编号 3 的人交换位置。
- `i = 4`。可以花费 1 费用与编号 3 的人交换位置，然后免费与编号 4 的人交换位置。
- `i = 5`。可以花费 1 费用与编号 3 的人交换位置，然后免费与编号 5 的人交换位置。

**示例 2：**

**输入:** cost = \[1,2,4,6,7\]

**输出:** \[1,1,1,1,1\]

**解释:**

可以花费 1 费用与编号 0 的人交换位置，然后可以免费到达队伍中的任何位置 `i`。

**提示**

- `1 <= n == cost.length <= 100`
- `1 <= cost[i] <= 100`

## English Statement

You are given an integer array `cost` of size `n`. You are currently at position `n` (at the end of the line) in a line of `n + 1` people (numbered from 0 to `n`).

You wish to move forward in the line, but each person in front of you charges a specific amount to **swap** places. The cost to swap with person `i` is given by `cost[i]`.

You are allowed to swap places with people as follows:

- If they are in front of you, you **must** pay them `cost[i]` to swap with them.
- If they are behind you, they can swap with you for free.

Return an array `answer` of size `n`, where `answer[i]` is the **minimum** total cost to reach each position `i` in the line.

**Example 1:**

**Input:** cost = \[5,3,4,1,3,2\]

**Output:** \[5,3,3,1,1,1\]

**Explanation:**

We can get to each position in the following way:

- `i = 0`. We can swap with person 0 for a cost of 5.
- `i = 1`. We can swap with person 1 for a cost of 3.
- `i = 2`. We can swap with person 1 for a cost of 3, then swap with person 2 for free.
- `i = 3`. We can swap with person 3 for a cost of 1.
- `i = 4`. We can swap with person 3 for a cost of 1, then swap with person 4 for free.
- `i = 5`. We can swap with person 3 for a cost of 1, then swap with person 5 for free.

**Example 2:**

**Input:** cost = \[1,2,4,6,7\]

**Output:** \[1,1,1,1,1\]

**Explanation:**

We can swap with person 0 for a cost of 1, then we will be able to reach any position `i` for free.

**Constraints:**

- `1 <= n == cost.length <= 100`
- `1 <= cost[i] <= 100`

## Hints

- Note that once you swap to a position with a lower cost, you can reach any later position for free.
- Use a min prefix array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minCosts(vector<int>& cost) {
        
    }
};
```

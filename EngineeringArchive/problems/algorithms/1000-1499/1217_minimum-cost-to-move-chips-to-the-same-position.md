---
id: "1217"
slug: "minimum-cost-to-move-chips-to-the-same-position"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","math"]
ac_rate: 75.08382229673093
likes: 238
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-move-chips-to-the-same-position/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-move-chips-to-the-same-position/"
---

# 1217. 玩筹码 / Minimum Cost to Move Chips to The Same Position

## 中文题目

有 `n` 个筹码。第 `i` 个筹码的位置是 `position[i]` 。

我们需要把所有筹码移到同一个位置。在一步中，我们可以将第 `i` 个筹码的位置从 `position[i]` 改变为:

- `position[i] + 2` 或 `position[i] - 2` ，此时 `cost = 0`
- `position[i] + 1` 或 `position[i] - 1` ，此时 `cost = 1`

返回将所有筹码移动到同一位置上所需要的 *最小代价* 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/08/15/chips_e1.jpg)

```
输入：position = [1,2,3]
输出：1
解释：第一步:将位置3的筹码移动到位置1，成本为0。
第二步:将位置2的筹码移动到位置1，成本= 1。
总成本是1。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2020/08/15/chip_e2.jpg)

```
输入：position = [2,2,2,3,3]
输出：2
解释：我们可以把位置3的两个筹码移到位置2。每一步的成本为1。总成本= 2。
```

**示例 3:**

```
输入：position = [1,1000000000]
输出：1
```

**提示：**

- `1 <= position.length <= 100`
- `1 <= position[i] <= 10^9`

## English Statement

We have `n` chips, where the position of the `ith` chip is `position[i]`.

We need to move all the chips to **the same position**. In one step, we can change the position of the `ith` chip from `position[i]` to:

- `position[i] + 2` or `position[i] - 2` with `cost = 0`.
- `position[i] + 1` or `position[i] - 1` with `cost = 1`.

Return *the minimum cost* needed to move all the chips to the same position.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/08/15/chips_e1.jpg)

```
Input: position = [1,2,3]
Output: 1
Explanation: First step: Move the chip at position 3 to position 1 with cost = 0.
Second step: Move the chip at position 2 to position 1 with cost = 1.
Total cost is 1.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/08/15/chip_e2.jpg)

```
Input: position = [2,2,2,3,3]
Output: 2
Explanation: We can move the two chips at position  3 to position 2. Each move has cost = 1. The total cost = 2.
```

**Example 3:**

```
Input: position = [1,1000000000]
Output: 1
```

**Constraints:**

- `1 <= position.length <= 100`
- `1 <= position[i] <= 10^9`

## Hints

- The first move keeps the parity of the element as it is.
- The second move changes the parity of the element.
- Since the first move is free, if all the numbers have the same parity, the answer would be zero.
- Find the minimum cost to make all the numbers have the same parity.

## Similar Questions

- [移动所有球到每个盒子所需的最小操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/) (Medium)
- [最小和分割](https://leetcode.cn/problems/split-with-minimum-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minCostToMoveChips(self, position: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCostToMoveChips(vector<int>& position) {
        
    }
};
```

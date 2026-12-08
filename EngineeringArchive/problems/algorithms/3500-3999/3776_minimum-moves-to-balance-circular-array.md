---
id: "3776"
slug: "minimum-moves-to-balance-circular-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 43.803203001009955
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-moves-to-balance-circular-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-moves-to-balance-circular-array/"
---

# 3776. 使循环数组余额非负的最少移动次数 / Minimum Moves to Balance Circular Array

## 中文题目

给你一个长度为 `n` 的 **环形** 数组 `balance`，其中 `balance[i]` 是第 `i` 个人的净余额。

在一次移动中，一个人可以将 **正好** 1 个单位的余额转移给他的左邻居或右邻居。

返回使每个人都拥有 **非负** 余额所需的 **最小** 移动次数。如果无法实现，则返回 `-1`。

**注意**：输入保证初始时 **至多** 有一个下标具有 **负** 余额。

**示例 1：**

**输入：**balance = \[5,1,-4\]

**输出：**4

**解释：**

一种最优的移动序列如下：

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [5, 0, -3]`
- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [4, 0, -2]`
- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [3, 0, -1]`
- 从 `i = 0` 移动 1 个单位到 `i = 2`，结果 `balance = [2, 0, 0]`

因此，所需的最小移动次数是 4。

**示例 2：**

**输入：**balance = \[1,2,-5,2\]

**输出：**6

**解释：**

一种最优的移动序列如下：

- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 1, -4, 2]`
- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -3, 2]`
- 从 `i = 3` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -2, 1]`
- 从 `i = 3` 移动 1 个单位到 `i = 2`，结果 `balance = [1, 0, -1, 0]`
- 从 `i = 0` 移动 1 个单位到 `i = 1`，结果 `balance = [0, 1, -1, 0]`
- 从 `i = 1` 移动 1 个单位到 `i = 2`，结果 `balance = [0, 0, 0, 0]`

因此，所需的最小移动次数是 6。

**示例 3：**

**输入：**balance = \[-3,2\]

**输出：**-1

**解释：**

对于 `balance = [-3, 2]`，无法使所有余额都非负，所以答案是 -1。

**提示：**

- `1 <= n == balance.length <= 105`
- `-109 <= balance[i] <= 109`
- `balance` 中初始至多有一个负值。

## English Statement

You are given a **circular** array `balance` of length `n`, where `balance[i]` is the net balance of person `i`.

In one move, a person can transfer **exactly** 1 unit of balance to either their left or right neighbor.

Return the **minimum** number of moves required so that every person has a **non-negative** balance. If it is impossible, return `-1`.

**Note**: You are guaranteed that **at most** 1 index has a **negative** balance initially.

**Example 1:**

**Input:** balance = \[5,1,-4\]

**Output:** 4

**Explanation:**

One optimal sequence of moves is:

- Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [5, 0, -3]`
- Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [4, 0, -2]`
- Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [3, 0, -1]`
- Move 1 unit from `i = 0` to `i = 2`, resulting in `balance = [2, 0, 0]`

Thus, the minimum number of moves required is 4.

**Example 2:**

**Input:** balance = \[1,2,-5,2\]

**Output:** 6

**Explanation:**

One optimal sequence of moves is:

- Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [1, 1, -4, 2]`
- Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [1, 0, -3, 2]`
- Move 1 unit from `i = 3` to `i = 2`, resulting in `balance = [1, 0, -2, 1]`
- Move 1 unit from `i = 3` to `i = 2`, resulting in `balance = [1, 0, -1, 0]`
- Move 1 unit from `i = 0` to `i = 1`, resulting in `balance = [0, 1, -1, 0]`
- Move 1 unit from `i = 1` to `i = 2`, resulting in `balance = [0, 0, 0, 0]`

Thus, the minimum number of moves required is 6.​​​

**Example 3:**

**Input:** balance = \[-3,2\]

**Output:** -1

**Explanation:**

**​​​​​​​**It is impossible to make all balances non-negative for `balance = [-3, 2]`, so the answer is -1.

**Constraints:**

- `1 <= n == balance.length <= 105`
- `-109 <= balance[i] <= 109`
- There is at most one negative value in `balance` initially.

## Hints

- If there is no negative value, then the answer is 0. If the total sum is less than 0, then the answer is -1.
- Sort the positive values in `nums` by their distance from the index with the negative value.
- Greedily use as many values as needed from the sorted `nums` to offset the current negative value.

## Similar Questions

- [使循环数组余额非负的最少移动次数 II](https://leetcode.cn/problems/minimum-moves-to-balance-circular-array-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, balance: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minMoves(vector<int>& balance) {
        
    }
};
```

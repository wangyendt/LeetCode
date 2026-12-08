---
id: "2350"
slug: "shortest-impossible-sequence-of-rolls"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 66.8230482377
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shortest-impossible-sequence-of-rolls/"
leetcode_com_url: "https://leetcode.com/problems/shortest-impossible-sequence-of-rolls/"
---

# 2350. 不可能得到的最短骰子序列 / Shortest Impossible Sequence of Rolls

## 中文题目

给你一个长度为 `n` 的整数数组 `rolls` 和一个整数 `k` 。你扔一个 `k` 面的骰子 `n` 次，骰子的每个面分别是 `1` 到 `k` ，其中第 `i` 次扔得到的数字是 `rolls[i]` 。

请你返回 **无法** 从 `rolls` 中得到的 **最短** 骰子子序列的长度。

扔一个 `k` 面的骰子 `len` 次得到的是一个长度为 `len` 的 **骰子子序列** 。

**注意** ，子序列只需要保持在原数组中的顺序，不需要连续。

**示例 1：**

```
输入：rolls = [4,2,1,2,3,3,2,4,1], k = 4
输出：3
解释：所有长度为 1 的骰子子序列 [1] ，[2] ，[3] ，[4] 都可以从原数组中得到。
所有长度为 2 的骰子子序列 [1, 1] ，[1, 2] ，... ，[4, 4] 都可以从原数组中得到。
子序列 [1, 4, 2] 无法从原数组中得到，所以我们返回 3 。
还有别的子序列也无法从原数组中得到。
```

**示例 2：**

```
输入：rolls = [1,1,2,2], k = 2
输出：2
解释：所有长度为 1 的子序列 [1] ，[2] 都可以从原数组中得到。
子序列 [2, 1] 无法从原数组中得到，所以我们返回 2 。
还有别的子序列也无法从原数组中得到，但 [2, 1] 是最短的子序列。
```

**示例 3：**

```
输入：rolls = [1,1,3,2,2,2,3,3], k = 4
输出：1
解释：子序列 [4] 无法从原数组中得到，所以我们返回 1 。
还有别的子序列也无法从原数组中得到，但 [4] 是最短的子序列。
```

**提示：**

- `n == rolls.length`
- `1 <= n <= 105`
- `1 <= rolls[i] <= k <= 105`

## English Statement

You are given an integer array `rolls` of length `n` and an integer `k`. You roll a `k` sided dice numbered from `1` to `k`, `n` times, where the result of the `ith` roll is `rolls[i]`.

Return *the length of the **shortest** sequence of rolls so that there's no such subsequence in* `rolls`.

A **sequence of rolls** of length `len` is the result of rolling a `k` sided dice `len` times.

**Example 1:**

```
Input: rolls = [4,2,1,2,3,3,2,4,1], k = 4
Output: 3
Explanation: Every sequence of rolls of length 1, [1], [2], [3], [4], can be taken from rolls.
Every sequence of rolls of length 2, [1, 1], [1, 2], ..., [4, 4], can be taken from rolls.
The sequence [1, 4, 2] cannot be taken from rolls, so we return 3.
Note that there are other sequences that cannot be taken from rolls.
```

**Example 2:**

```
Input: rolls = [1,1,2,2], k = 2
Output: 2
Explanation: Every sequence of rolls of length 1, [1], [2], can be taken from rolls.
The sequence [2, 1] cannot be taken from rolls, so we return 2.
Note that there are other sequences that cannot be taken from rolls but [2, 1] is the shortest.
```

**Example 3:**

```
Input: rolls = [1,1,3,2,2,2,3,3], k = 4
Output: 1
Explanation: The sequence [4] cannot be taken from rolls, so we return 1.
Note that there are other sequences that cannot be taken from rolls but [4] is the shortest.
```

**Constraints:**

- `n == rolls.length`
- `1 <= n <= 105`
- `1 <= rolls[i] <= k <= 105`

## Hints

- How can you find the minimum index such that all sequences of length 1 can be formed from the start until that index?
- Starting from the previous minimum index, what is the next index such that all sequences of length 2 can be formed?
- Can you extend the idea to sequences of length 3 and more?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shortestSequence(self, rolls: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int shortestSequence(vector<int>& rolls, int k) {
        
    }
};
```

---
id: "4137"
slug: "sort-array-using-prefix-reversals-ii"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 70.35110533159948
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-array-using-prefix-reversals-ii/"
leetcode_com_url: "https://leetcode.com/problems/sort-array-using-prefix-reversals-ii/"
---

# 4137. 通过反转前缀对数组排序 II / Sort Array Using Prefix Reversals II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，其中 `nums` 是区间 `[0, n - 1]` 内所有整数的一个 **排列**。

另给你两个长度相同的整数数组 `pre` 和 `cost`。

每次操作，选择一个下标 `i`，反转 `nums` 的前 `pre[i]` 个元素，代价为 `cost[i]`。你可以执行任意次操作。

例如，反转 `[3, 0, 2, 1]` 的前 3 个元素，得到 `[2, 0, 3, 1]`。

返回将数组按 **升序** 排列所需的 **最小总代价**。如果 **无法** 对数组完成排序，则返回 -1。

数组的 **前缀** 由其前 `x` 个元素组成，其中 `1 <= x <= n`。

**排列** 是将一个数组的所有元素重新排列后得到的序列。

**示例 1：**

**输入：** nums = \[3,2,0,1\], pre = \[2,3,4\], cost = \[2,3,7\]

**输出：** 9

**解释：**

- 反转前 `pre[2] = 4` 个元素，代价为 `cost[2] = 7`，得到 `nums = [1, 0, 2, 3]`。
- 反转前 `pre[0] = 2` 个元素，代价为 `cost[0] = 2`，得到 `nums = [0, 1, 2, 3]`。
- 总代价为 `7 + 2 = 9`。

**示例 2：**

**输入：** nums = \[2,1,0\], pre = \[2,1\], cost = \[5,8\]

**输出：** -1

**解释：**

使用给定的前缀长度无法完成排序，因此答案为 -1。

**示例 3：**

**输入：** nums = \[0,1,3,2\], pre = \[2,3,4\], cost = \[1,1,9\]

**输出：** 12

**解释：**

- 反转前 `pre[1] = 3` 个元素，代价为 `cost[1] = 1`，得到 `nums = [3, 1, 0, 2]`。
- 反转前 `pre[2] = 4` 个元素，代价为 `cost[2] = 9`，得到 `nums = [2, 0, 1, 3]`。
- 反转前 `pre[1] = 3` 个元素，代价为 `cost[1] = 1`，得到 `nums = [1, 0, 2, 3]`。
- 反转前 `pre[0] = 2` 个元素，代价为 `cost[0] = 1`，得到 `nums = [0, 1, 2, 3]`。
- 总代价为 `1 + 9 + 1 + 1 = 12`。

**提示：**

- `1 <= n == nums.length <= 8`
- `0 <= nums[i] <= n - 1`
- `1 <= pre.length == cost.length <= n`
- `1 <= pre[i] <= n`
- `1 <= cost[i] <= 105`
- `nums` 是从 0 到 `n - 1` 的所有整数的一个排列。
- `pre` 中的整数 **互不相同**。

## English Statement

You are given an integer array `nums` of length `n`, where `nums` is a **permutation** of the integers in the range `[0, n - 1]`.

You are also given two integer arrays `pre` and `cost` of the same length.

In one operation, choose an index `i`, reverse the prefix of `nums` of length `pre[i]`, and pay `cost[i]`. You may perform any number of operations.

For example, reversing the first 3 elements of `[3, 0, 2, 1]` results in `[2, 0, 3, 1]`.

Return the **minimum total cost** required to sort the array in **ascending** order. If it is **impossible** to sort the array, return -1.

**Example 1:**

**Input:** nums = \[3,2,0,1\], pre = \[2,3,4\], cost = \[2,3,7\]

**Output:** 9

**Explanation:**

- Reverse `pre[2] = 4` elements with `cost[2] = 7` to get `nums = [1, 0, 2, 3]`.
- Reverse `pre[0] = 2` elements with `cost[0] = 2` to get `nums = [0, 1, 2, 3]`.
- The total cost is `7 + 2 = 9`.

**Example 2:**

**Input:** nums = \[2,1,0\], pre = \[2,1\], cost = \[5,8\]

**Output:** -1

**Explanation:**

It is impossible to sort the array using the given prefix lengths, so the answer is -1.

**Example 3:**

**Input:** nums = \[0,1,3,2\], pre = \[2,3,4\], cost = \[1,1,9\]

**Output:** 12

**Explanation:**

- Reverse `pre[1] = 3` elements with `cost[1] = 1` to get `nums = [3, 1, 0, 2]`.
- Reverse `pre[2] = 4` elements with `cost[2] = 9` to get `nums = [2, 0, 1, 3]`.
- Reverse `pre[1] = 3` elements with `cost[1] = 1` to get `nums = [1, 0, 2, 3]`.
- Reverse `pre[0] = 2` elements with `cost[0] = 1` to get `nums = [0, 1, 2, 3]`.
- The total cost is `1 + 9 + 1 + 1 = 12`.

**Constraints:**

- `1 <= n == nums.length <= 8`
- `0 <= nums[i] <= n - 1`
- `1 <= pre.length == cost.length <= n`
- `1 <= pre[i] <= n`
- `1 <= cost[i] <= 105`
- `nums` is a permutation of integers from 0 to `n - 1`.
- `pre` consists of **unique** integers.

## Hints

- Since n is at most 8, there are at most 8! = 40320 different permutations.
- Treat each permutation as a graph vertex. Reversing its first pre\[i\] elements gives a neighboring vertex connected by an edge of weight cost\[i\].
- The edge weights are positive but may differ. Use Dijkstra's algorithm to find the minimum cost from nums to the sorted permutation.
- Encode each permutation as a string or integer and store its smallest known cost. If the sorted permutation is unreachable, return -1.

## Similar Questions

- [使用前缀反转对数组进行排序](https://leetcode.cn/problems/sort-array-using-prefix-reversals/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sortArray(vector<int>& nums, vector<int>& pre, vector<int>& cost) {
        
    }
};
```

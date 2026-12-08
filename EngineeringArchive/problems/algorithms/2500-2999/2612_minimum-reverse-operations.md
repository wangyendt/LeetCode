---
id: "2612"
slug: "minimum-reverse-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","union-find","array","hash-table","ordered-set"]
ac_rate: 36.892687202604556
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-reverse-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimum-reverse-operations/"
---

# 2612. 最少翻转操作数 / Minimum Reverse Operations

## 中文题目

给定一个整数 `n` 和一个整数 `p`，它们表示一个长度为 `n` 且除了下标为 `p` 处是 `1` 以外，其他所有数都是 `0` 的数组 `arr`。同时给定一个整数数组 `banned` ，它包含数组中的一些限制位置。在 `arr` 上进行下列操作：

- 如果单个 1 不在 `banned` 中的位置上，反转大小为 `k` 的 **子数组**。

返回一个包含 `n` 个结果的整数数组 `answer`，其中第 `i` 个结果是将 `1` 放到位置 `i` 处所需的 **最少** 翻转操作次数，如果无法放到位置 `i` 处，此数为 `-1` 。

**示例 1：**

**输入：**n = 4, p = 0, banned = \[1,2\], k = 4

**输出：**\[0,-1,-1,1\]

**解释：**

- 一开始 1 位于位置 0，因此我们需要在位置 0 上的操作数是 0。
- 我们不能将 1 放置在被禁止的位置上，所以位置 1 和 2 的答案是 -1。
- 执行大小为 4 的操作以反转整个数组。
- 在一次操作后，1 位于位置 3，因此位置 3 的答案是 1。

**示例 2：**

**输入：**n = 5, p = 0, banned = \[2,4\], k = 3

**输出：**\[0,-1,-1,-1,-1\]

**解释：**

- 一开始 1 位于位置 0，因此我们需要在位置 0 上的操作数是 0。
- 我们不能在 `[0, 2]` 的子数组位置上执行操作，因为位置 2 在 banned 中。
- 由于 1 不能够放置在位置 2 上，使用更多操作将 1 放置在其它位置上是不可能的。

**示例 3：**

**输入：**n = 4, p = 2, banned = \[0,1,3\], k = 1

**输出：**\[-1,-1,0,-1\]

**解释：**

执行大小为 1 的操作，且 1 永远不会改变位置。

**提示：**

- `1 <= n <= 105`
- `0 <= p <= n - 1`
- `0 <= banned.length <= n - 1`
- `0 <= banned[i] <= n - 1`
- `1 <= k <= n `
- `banned[i] != p`
- `banned` 中的值 **互不相同** 。

## English Statement

You are given an integer `n` and an integer `p` representing an array `arr` of length `n` where all elements are set to 0's, except position `p` which is set to 1. You are also given an integer array `banned` containing restricted positions. Perform the following operation on `arr`:

- Reverse a **subarray** with size `k` if the single 1 is not set to a position in `banned`.

Return an integer array `answer` with `n` results where the `ith` result is the **minimum** number of operations needed to bring the single 1 to position `i` in `arr`, or -1 if it is impossible.

**Example 1:**

**Input:** n = 4, p = 0, banned = \[1,2\], k = 4

**Output:** \[0,-1,-1,1\]

**Explanation:**

- Initially 1 is placed at position 0 so the number of operations we need for position 0 is 0.
- We can never place 1 on the banned positions, so the answer for positions 1 and 2 is -1.
- Perform the operation of size 4 to reverse the whole array.
- After a single operation 1 is at position 3 so the answer for position 3 is 1.

**Example 2:**

**Input:** n = 5, p = 0, banned = \[2,4\], k = 3

**Output:** \[0,-1,-1,-1,-1\]

**Explanation:**

- Initially 1 is placed at position 0 so the number of operations we need for position 0 is 0.
- We cannot perform the operation on the subarray positions `[0, 2]` because position 2 is in banned.
- Because 1 cannot be set at position 2, it is impossible to set 1 at other positions in more operations.

**Example 3:**

**Input:** n = 4, p = 2, banned = \[0,1,3\], k = 1

**Output:** \[-1,-1,0,-1\]

**Explanation:**

Perform operations of size 1 and 1 never changes its position.

**Constraints:**

- `1 <= n <= 105`
- `0 <= p <= n - 1`
- `0 <= banned.length <= n - 1`
- `0 <= banned[i] <= n - 1`
- `1 <= k <= n `
- `banned[i] != p`
- all values in `banned` are **unique**

## Hints

- Can we use a breadth-first search to find the minimum number of operations?
- Find the beginning and end indices of the subarray of size k that can be reversed to bring 1 to a particular position.
- Can we visit every index or do we need to consider the parity of k?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minReverseOperations(self, n: int, p: int, banned: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minReverseOperations(int n, int p, vector<int>& banned, int k) {
        
    }
};
```

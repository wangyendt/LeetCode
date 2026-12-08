---
id: "1866"
slug: "number-of-ways-to-rearrange-sticks-with-k-sticks-visible"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 65.29300168634065
likes: 87
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-rearrange-sticks-with-k-sticks-visible/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-rearrange-sticks-with-k-sticks-visible/"
---

# 1866. 恰有 K 根木棍可以看到的排列数目 / Number of Ways to Rearrange Sticks With K Sticks Visible

## 中文题目

有 `n` 根长度互不相同的木棍，长度为从 `1` 到 `n` 的整数。请你将这些木棍排成一排，并满足从左侧 **可以看到** **恰好** `k` 根木棍。从左侧 **可以看到** 木棍的前提是这个木棍的 **左侧** 不存在比它 **更长的** 木棍。

- 例如，如果木棍排列为 `[1,3,2,5,4]` ，那么从左侧可以看到的就是长度分别为 `1`、`3` 、`5` 的木棍。

给你 `n` 和 `k` ，返回符合题目要求的排列 **数目** 。由于答案可能很大，请返回对 `109 + 7` **取余** 的结果。

**示例 1：**

```
输入：n = 3, k = 2
输出：3
解释：[1,3,2], [2,3,1] 和 [2,1,3] 是仅有的能满足恰好 2 根木棍可以看到的排列。
可以看到的木棍已经用粗体+斜体标识。
```

**示例 2：**

```
输入：n = 5, k = 5
输出：1
解释：[1,2,3,4,5] 是唯一一种能满足全部 5 根木棍可以看到的排列。
可以看到的木棍已经用粗体+斜体标识。
```

**示例 3：**

```
输入：n = 20, k = 11
输出：647427950
解释：总共有 647427950 (mod 109 + 7) 种能满足恰好有 11 根木棍可以看到的排列。
```

**提示：**

- `1 <= n <= 1000`
- `1 <= k <= n`

## English Statement

There are `n` uniquely-sized sticks whose lengths are integers from `1` to `n`. You want to arrange the sticks such that **exactly** `k` sticks are **visible** from the left. A stick is **visible** from the left if there are no **longer** sticks to the **left** of it.

- For example, if the sticks are arranged `[1,3,2,5,4]`, then the sticks with lengths `1`, `3`, and `5` are visible from the left.

Given `n` and `k`, return *the **number** of such arrangements*. Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 3, k = 2
Output: 3
Explanation: [1,3,2], [2,3,1], and [2,1,3] are the only arrangements such that exactly 2 sticks are visible.
The visible sticks are underlined.
```

**Example 2:**

```
Input: n = 5, k = 5
Output: 1
Explanation: [1,2,3,4,5] is the only arrangement such that all 5 sticks are visible.
The visible sticks are underlined.
```

**Example 3:**

```
Input: n = 20, k = 11
Output: 647427950
Explanation: There are 647427950 (mod 109 + 7) ways to rearrange the sticks such that exactly 11 sticks are visible.
```

**Constraints:**

- `1 <= n <= 1000`
- `1 <= k <= n`

## Hints

- Is there a way to build the solution from a base case?
- How many ways are there if we fix the position of one stick?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int rearrangeSticks(int n, int k) {
        
    }
};
```

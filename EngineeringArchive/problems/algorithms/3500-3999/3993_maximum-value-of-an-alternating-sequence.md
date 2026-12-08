---
id: "3993"
slug: "maximum-value-of-an-alternating-sequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 43.26982175783651
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-of-an-alternating-sequence/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-of-an-alternating-sequence/"
---

# 3993. 交替数列的最大元素 / Maximum Value of an Alternating Sequence

## 中文题目

给你三个整数 `n`、`s` 和 `m`。

如果一个长度为 `n` 的整数序列 `seq` 满足以下条件，则认为它是 **有效** 的：

- `seq[0] = s`。
- 序列是 **交替** 的，这意味着：

  - `seq[0] > seq[1] < seq[2] > ...`，或者
  - `seq[0] < seq[1] > seq[2] < ...`。
- 对于每个相邻元素对，`|seq[i] - seq[i - 1]| <= m`。

长度为 1 的序列被认为是交替的。

返回任何有效序列中可能出现的 **最大** 元素。

**示例 1：**

**输入：** n = 4, s = 3, m = 5

**输出：** 12

**解释：**

- 一个有效的序列是 `[3, 8, 7, 12]`。
- 序列中的最大元素是 12。

**示例 2：**

**输入：** n = 2, s = 4, m = 3

**输出：** 7

**解释：**

- 一个有效的序列是 `[4, 7]`。
- 序列中的最大元素是 7。

**提示：**

- `1 <= n, s <= 109`
- `1 <= m <= 105`

## English Statement

You are given three integers `n`, `s`, and `m`.

A sequence `seq` of integers of length `n` is considered **valid** if:

- `seq[0] = s`.
- The sequence is **alternating**, meaning that either:

  - `seq[0] > seq[1] < seq[2] > ...`, or
  - `seq[0] < seq[1] > seq[2] < ...`.
- For every adjacent pair, `|seq[i] - seq[i - 1]| <= m`.

A sequence of length 1 is considered alternating.

Return the **maximum** possible element that can appear in any valid sequence.

**Example 1:**

**Input:** n = 4, s = 3, m = 5

**Output:** 12

**Explanation:**

- One valid sequence is `[3, 8, 7, 12]`.
- The maximum element in the sequence is 12.

**Example 2:**

**Input:** n = 2, s = 4, m = 3

**Output:** 7

**Explanation:**

- One valid sequence is `[4, 7]`.
- The maximum element in the sequence is 7.

**Constraints:**

- `1 <= n, s <= 109`
- `1 <= m <= 105`

## Hints

- To make values grow as much as possible, use the maximum allowed increase `m` when moving to a high point.
- Between two high points, there must be a lower element. To lose as little value as possible, make that lower element smaller by only `1`.
- Therefore, after the first high point, every two additional positions can increase the maximum reachable high value by `m - 1`.
- Consider both possible alternating patterns: starting with a decrease and starting with an increase.
- Handle `n == 1` separately.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumValue(self, n: int, s: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumValue(int n, int s, int m) {
        
    }
};
```

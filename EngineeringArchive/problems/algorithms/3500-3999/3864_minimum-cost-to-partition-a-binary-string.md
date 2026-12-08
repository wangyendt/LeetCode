---
id: "3864"
slug: "minimum-cost-to-partition-a-binary-string"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","divide-and-conquer","prefix-sum"]
ac_rate: 56.312516896458504
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-partition-a-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-partition-a-binary-string/"
---

# 3864. 划分二进制字符串的最小费用 / Minimum Cost to Partition a Binary String

## 中文题目

给你一个二进制字符串 `s` 和两个整数 `encCost` 与 `flatCost`。

对于每个下标 `i`，`s[i] = '1'` 表示第 `i` 个元素是敏感的，而 `s[i] = '0'` 表示它不是敏感的。

该字符串必须被划分为 **分段**。最初，整个字符串形成一个单一的分段。

对于一个长度为 `L` 且包含 `X` 个敏感元素的分段:

- 如果 `X = 0`，费用为 `flatCost`。
- 如果 `X > 0`，费用为 `L * X * encCost`。

如果一个分段具有 **偶数长度**，你可以将其拆分为两个长度 **相等** 的 **连续分段**，此次拆分的费用是所得分段的 **费用之和**。

返回一个整数，表示所有有效划分中的 **最小可能总费用**。

**示例 1：**

**输入：** s = "1010", encCost = 2, flatCost = 1

**输出：** 6

**解释：**

- 整个字符串 `s = "1010"` 长度为 4，包含 2 个敏感元素，费用为 `4 * 2 * 2 = 16`。
- 由于长度为偶数，它可以被拆分为 `"10"` 和 `"10"`。每个分段长度为 2 且包含 1 个敏感元素，因此每个分段的费用为 `2 * 1 * 2 = 4`，总计 8。
- 将两个分段继续拆分为四个单字符分段，得到 `"1"`、`"0"`、`"1"` 和 `"0"`。包含 `"1"` 的分段长度为 1 且恰好有一个敏感元素，费用为 `1 * 1 * 2 = 2`；而包含 `"0"` 的分段没有敏感元素，因此费用为 `flatCost = 1`。
- 因此总费用为 `2 + 1 + 2 + 1 = 6`，这是最小可能的总费用。

**示例 2：**

**输入：** s = "1010", encCost = 3, flatCost = 10

**输出：** 12

**解释：**

- 整个字符串 `s = "1010"` 长度为 4，包含 2 个敏感元素，费用为 `4 * 2 * 3 = 24`。
- 由于长度为偶数，它可以被拆分为两个分段 `"10"` 和 `"10"`。
- 每个分段长度为 2 且包含一个敏感元素，因此每个分段费用为 `2 * 1 * 3 = 6`，总计 12，这是最小可能的总费用。

**示例 3：**

**输入：** s = "00", encCost = 1, flatCost = 2

**输出：** 2

**解释：**

字符串 `s = "00"` 长度为 2 且不包含敏感元素，因此将其作为一个单一分段存储的费用为 `flatCost = 2`，这是最小可能的总费用。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由 `'0'` 和 `'1'` 组成。
- `1 <= encCost, flatCost <= 105`

## English Statement

You are given a binary string `s` and two integers `encCost` and `flatCost`.

For each index `i`, `s[i] = '1'` indicates that the `ith` element is sensitive, and `s[i] = '0'` indicates that it is not.

The string must be partitioned into **segments**. Initially, the entire string forms a single segment.

For a segment of length `L` containing `X` sensitive elements:

- If `X = 0`, the cost is `flatCost`.
- If `X > 0`, the cost is `L * X * encCost`.

If a segment has **even length**, you may split it into **two contiguous segments** of **equal** length and the cost of this split is the **sum** of **costs** of the resulting segments.

Return an integer denoting the **minimum possible total cost** over all valid partitions.

**Example 1:**

**Input:** s = "1010", encCost = 2, flatCost = 1

**Output:** 6

**Explanation:**

- The entire string `s = "1010"` has length 4 and contains 2 sensitive elements, giving a cost of `4 * 2 * 2 = 16`.
- Since the length is even, it can be split into `"10"` and `"10"`. Each segment has length 2 and contains 1 sensitive element, so each costs `2 * 1 * 2 = 4`, giving a total of 8.
- Splitting both segments into four single-character segments yields the segments `"1"`, `"0"`, `"1"`, and `"0"`. A segment containing `"1"` has length 1 and exactly one sensitive element, giving a cost of `1 * 1 * 2 = 2`, while a segment containing `"0"` has no sensitive elements and therefore costs `flatCost = 1`.
- ​​​​​​​The total cost is thus `2 + 1 + 2 + 1 = 6`, which is the minimum possible total cost.

**Example 2:**

**Input:** s = "1010", encCost = 3, flatCost = 10

**Output:** 12

**Explanation:**

- The entire string `s = "1010"` has length 4 and contains 2 sensitive elements, giving a cost of `4 * 2 * 3 = 24`.
- Since the length is even, it can be split into two segments `"10"` and `"10"`.
- Each segment has length 2 and contains one sensitive element, so each costs `2 * 1 * 3 = 6`, giving a total of 12, which is the minimum possible total cost.

**Example 3:**

**Input:** s = "00", encCost = 1, flatCost = 2

**Output:** 2

**Explanation:**

The string `s = "00"` has length 2 and contains no sensitive elements, so storing it as a single segment costs `flatCost = 2`, which is the minimum possible total cost.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of `'0'` and `'1'`.
- `1 <= encCost, flatCost <= 105`

## Hints

- Use divide and conquer: recursively evaluate each segment; if its length is even you may split it into two equal halves.
- For a segment, let `cost_no_split = (X == 0 ? flatCost : L * X * encCost)`. If length is even, compute `cost_split = cost(left) + cost(right)` and take the minimum.
- Precompute prefix sums of ones so `X` (number of '1's) for any segment is O(1).
- Each segment is processed only once during recursive splitting, so memoization is unnecessary. Use divide and conquer to compute the minimum cost directly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, s: str, encCost: int, flatCost: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(string s, int encCost, int flatCost) {
        
    }
};
```

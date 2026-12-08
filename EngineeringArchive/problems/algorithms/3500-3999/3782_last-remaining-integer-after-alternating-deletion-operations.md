---
id: "3782"
slug: "last-remaining-integer-after-alternating-deletion-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["recursion","math"]
ac_rate: 68.64988558352402
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/last-remaining-integer-after-alternating-deletion-operations/"
leetcode_com_url: "https://leetcode.com/problems/last-remaining-integer-after-alternating-deletion-operations/"
---

# 3782. 交替删除操作后最后剩下的整数 / Last Remaining Integer After Alternating Deletion Operations

## 中文题目

给你一个整数 `n`。

我们将 1 到 `n` 的整数按从左到右的顺序排成一个序列。然后，**交替** 地执行以下两种操作，直到只剩下一个整数为止，从操作 1 开始：

- **操作 1**：从左侧开始，隔一个数删除一个数。
- **操作 2**：从右侧开始，隔一个数删除一个数。

返回最后剩下的那个整数。

**示例 1：**

**输入：** n = 8

**输出：** 3

**解释：**

- 写下序列 `[1, 2, 3, 4, 5, 6, 7, 8]`。
- 从左侧开始，我们删除每隔一个数字：`[1, 2, 3, 4, 5, 6, 7, 8]`。剩下的整数是 `[1, 3, 5, 7]`。
- 从右侧开始，我们删除每隔一个数字：`[1, 3, 5, 7]`。剩下的整数是 `[3, 7]`。
- 从左侧开始，我们删除每隔一个数字：`[3, 7]`。剩下的整数是 `[3]`。

**示例 2：**

**输入：** n = 5

**输出：** 1

**解释：**

- 写下序列 `[1, 2, 3, 4, 5]`。
- 从左侧开始，我们删除每隔一个数字：`[1, 2, 3, 4, 5]`。剩下的整数是 `[1, 3, 5]`。
- 从右侧开始，我们删除每隔一个数字：`[1, 3, 5]`。剩下的整数是 `[1, 5]`。
- 从左侧开始，我们删除每隔一个数字：`[1, 5]`。剩下的整数是 `[1]`。

**示例 3：**

**输入：** n = 1

**输出：** 1

**解释：**

- 写下序列 `[1]`。
- 最后剩下的整数是 1。

**提示：**

- `1 <= n <= 1015`

## English Statement

You are given an integer `n`.

We write the integers from 1 to `n` in a sequence from left to right. Then, **alternately** apply the following two operations until only one integer remains, starting with operation 1:

- **Operation 1**: Starting from the left, delete every second number.
- **Operation 2**: Starting from the right, delete every second number.

Return the last remaining integer.

**Example 1:**

**Input:** n = 8

**Output:** 3

**Explanation:**

- Write `[1, 2, 3, 4, 5, 6, 7, 8]` in a sequence.
- Starting from the left, we delete every second number: `[1, 2, 3, 4, 5, 6, 7, 8]`. The remaining integers are `[1, 3, 5, 7]`.
- Starting from the right, we delete every second number: `[1, 3, 5, 7]`. The remaining integers are `[3, 7]`.
- Starting from the left, we delete every second number: `[3, 7]`. The remaining integer is `[3]`.

**Example 2:**

**Input:** n = 5

**Output:** 1

**Explanation:**

- Write `[1, 2, 3, 4, 5]` in a sequence.
- Starting from the left, we delete every second number: `[1, 2, 3, 4, 5]`. The remaining integers are `[1, 3, 5]`.
- Starting from the right, we delete every second number: `[1, 3, 5]`. The remaining integers are `[1, 5]`.
- Starting from the left, we delete every second number: `[1, 5]`. The remaining integer is `[1]`.

**Example 3:**

**Input:** n = 1

**Output:** 1

**Explanation:**

- Write `[1]` in a sequence.
- The last remaining integer is 1.

**Constraints:**

- `1 <= n <= 1015`

## Hints

- Use divide and conquer.
- Maintain the start value, remaining length, and current direction using recursion.
- Track the current direction (left or right) and update the start value based on the parity of the remaining length.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lastInteger(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long lastInteger(long long n) {
        
    }
};
```

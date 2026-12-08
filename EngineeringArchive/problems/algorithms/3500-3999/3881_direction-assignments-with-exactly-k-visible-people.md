---
id: "3881"
slug: "direction-assignments-with-exactly-k-visible-people"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","combinatorics"]
ac_rate: 34.90589711417817
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/direction-assignments-with-exactly-k-visible-people/"
leetcode_com_url: "https://leetcode.com/problems/direction-assignments-with-exactly-k-visible-people/"
---

# 3881. 恰好看到 K 个人的方向选择 / Direction Assignments with Exactly K Visible People

## 中文题目

给你三个整数 `n`、`pos` 和 `k`。

有 `n` 个人排成一排，下标从 0 到 `n - 1`。每个人 **独立地** 选择一个方向：

- `'L'`：只对他们 **右边** 的人 **可见**
- `'R'`：只对他们 **左边** 的人 **可见**

位于下标 `pos` 的人看其他人的方式如下：

- 一个 `i < pos` 的人可见当且仅当他们选择 `'L'`。
- 一个 `i > pos` 的人可见当且仅当他们选择 `'R'`。

返回可能的方向分配数量，使得位于下标 `pos` 的人 **恰好** 看到 `k` 个人。

由于答案可能很大，请将其对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：** n = 3, pos = 1, k = 0

**输出：** 2

**解释：**

- 下标 0 在 `pos = 1` 的左侧，下标 2 在 `pos = 1` 的右侧。
- 为了看到 `k = 0` 个人，下标 0 必须选择 `'R'`，且下标 2 必须选择 `'L'`，这样两人都不可见。
- 位于下标 1 的人可以选择 `'L'` 或 `'R'`，因为这不会影响计数。因此，答案是 2。

**示例 2：**

**输入：** n = 3, pos = 2, k = 1

**输出：** 4

**解释：**

- 下标 0 和下标 1 在 `pos = 2` 的左侧，右侧没有下标。
- 为了看到 `k = 1` 个人，下标 0 或下标 1 中必须恰好有一个选择 `'L'`，另一个必须选择 `'R'`。
- 有 2 种方法可以选择哪个下标从左侧可见。
- 位于下标 2 的人可以选择 `'L'` 或 `'R'`，因为这不会影响计数。因此，答案是 `2 + 2 = 4`。

**示例 3：**

**输入：** n = 1, pos = 0, k = 0

**输出：** 2

**解释：**

- `pos = 0` 的左侧或右侧没有下标。
- 为了看到 `k = 0` 个人，不需要额外的条件。
- 位于下标 0 的人可以选择 `'L'` 或 `'R'`。因此，答案是 2。

**提示：**

- `1 <= n <= 105`
- `0 <= pos, k <= n - 1`

## English Statement

You are given three integers `n`, `pos`, and `k`.

There are `n` people standing in a line indexed from 0 to `n - 1`. Each person **independently** chooses a direction:

- `'L'`: **visible** only to people on their **right**
- `'R'`: **visible** only to people on their **left**

A person at index `pos` sees others as follows:

- A person `i < pos` is visible if and only if they choose `'L'`.
- A person `i > pos` is visible if and only if they choose `'R'`.

Return the number of possible direction assignments such that the person at index `pos` sees **exactly** `k` people.

Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** n = 3, pos = 1, k = 0

**Output:** 2

**Explanation:**​​​​​​​

- Index 0 is to the left of `pos = 1`, and index 2 is to the right of `pos = 1`.
- To see `k = 0` people, index 0 must choose `'R'` and index 2 must choose `'L'`, keeping both invisible.
- The person at index 1 can choose `'L'` or `'R'` since it does not affect the count. Thus, the answer is 2.

**Example 2:**

**Input:** n = 3, pos = 2, k = 1

**Output:** 4

**Explanation:**

- Index 0 and index 1 are left of `pos = 2`, and there is no index to the right.
- To see `k = 1` person, exactly one of index 0 or index 1 must choose `'L'`, and the other must choose `'R'`.
- There are 2 ways to choose which index is visible from the left.
- The person at index 2 can choose `'L'` or `'R'` since it does not affect the count. Thus, the answer is `2 + 2 = 4`.

**Example 3:**

**Input:** n = 1, pos = 0, k = 0

**Output:** 2

**Explanation:**

- There are no indices to the left or right of `pos = 0`.
- To see `k = 0` people, no additional condition is required.
- The person at index 0 can choose `'L'` or `'R'`. Thus, the answer is 2.

**Constraints:**

- `1 <= n <= 105`
- `0 <= pos, k <= n - 1`

## Hints

- Use combinatorics
- Count the visible people on the left and right independently. Let `a = pos` and `b = n - pos - 1`.
- To see exactly `k` people, choose `i` visible people from the left side and `k - i` from the right side.
- Each chosen left person must pick `L`, each chosen right person must pick `R`, and every other person can pick either direction.
- Sum over all valid `i`, multiplying the two binomial choices and the free choices for the remaining people.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countVisiblePeople(self, n: int, pos: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countVisiblePeople(int n, int pos, int k) {
        
    }
};
```

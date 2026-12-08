---
id: "3405"
slug: "count-the-number-of-arrays-with-k-matching-adjacent-elements"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","combinatorics","fermats-little-theorem"]
ac_rate: 58.459979736575484
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/"
---

# 3405. 统计恰好有 K 个相等相邻元素的数组数目 / Count the Number of Arrays with K Matching Adjacent Elements

## 中文题目

给你三个整数 `n` ，`m` ，`k` 。长度为 `n` 的 **好数组** `arr` 定义如下：

- `arr` 中每个元素都在 **闭 区间** `[1, m]` 中。
- **恰好** 有 `k` 个下标 `i` （其中 `1 <= i < n`）满足 `arr[i - 1] == arr[i]` 。

请你返回可以构造出的 **好数组** 数目。

由于答案可能会很大，请你将它对 `109 + 7` **取余** 后返回。

**示例 1：**

**输入：**n = 3, m = 2, k = 1

**输出：**4

**解释：**

- 总共有 4 个好数组，分别是 `[1, 1, 2]` ，`[1, 2, 2]` ，`[2, 1, 1]` 和 `[2, 2, 1]` 。
- 所以答案为 4 。

**示例 2：**

**输入：**n = 4, m = 2, k = 2

**输出：**6

**解释：**

- 好数组包括 `[1, 1, 1, 2]` ，`[1, 1, 2, 2]` ，`[1, 2, 2, 2]` ，`[2, 1, 1, 1]` ，`[2, 2, 1, 1]` 和 `[2, 2, 2, 1]` 。
- 所以答案为 6 。

**示例 3：**

**输入：**n = 5, m = 2, k = 0

**输出：**2

**解释：**

- 好数组包括 `[1, 2, 1, 2, 1]` 和 `[2, 1, 2, 1, 2]` 。
- 所以答案为 2 。

**提示：**

- `1 <= n <= 105`
- `1 <= m <= 105`
- `0 <= k <= n - 1`

## English Statement

You are given three integers `n`, `m`, `k`. A **good array** `arr` of size `n` is defined as follows:

- Each element in `arr` is in the **inclusive** range `[1, m]`.
- *Exactly* `k` indices `i` (where `1 <= i < n`) satisfy the condition `arr[i - 1] == arr[i]`.

Return the number of **good arrays** that can be formed.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** n = 3, m = 2, k = 1

**Output:** 4

**Explanation:**

- There are 4 good arrays. They are `[1, 1, 2]`, `[1, 2, 2]`, `[2, 1, 1]` and `[2, 2, 1]`.
- Hence, the answer is 4.

**Example 2:**

**Input:** n = 4, m = 2, k = 2

**Output:** 6

**Explanation:**

- The good arrays are `[1, 1, 1, 2]`, `[1, 1, 2, 2]`, `[1, 2, 2, 2]`, `[2, 1, 1, 1]`, `[2, 2, 1, 1]` and `[2, 2, 2, 1]`.
- Hence, the answer is 6.

**Example 3:**

**Input:** n = 5, m = 2, k = 0

**Output:** 2

**Explanation:**

- The good arrays are `[1, 2, 1, 2, 1]` and `[2, 1, 2, 1, 2]`. Hence, the answer is 2.

**Constraints:**

- `1 <= n <= 105`
- `1 <= m <= 105`
- `0 <= k <= n - 1`

## Hints

- The first position `arr[0]` has `m` choices.
- For each of the remaining `n - 1` indices, `0 < i < n`, select `k` positions from left to right and set `arr[i] = arr[i - 1]`.
- For all other indices, `set arr[i] != arr[i - 1]` with (`m - 1`) choices for each of the `n - 1 - k` positions.

## Similar Questions

- [统计好数字的数目](https://leetcode.cn/problems/count-good-numbers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countGoodArrays(self, n: int, m: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodArrays(int n, int m, int k) {
        
    }
};
```

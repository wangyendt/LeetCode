---
id: "3869"
slug: "count-fancy-numbers-in-a-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 45.76202118989405
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-fancy-numbers-in-a-range/"
leetcode_com_url: "https://leetcode.com/problems/count-fancy-numbers-in-a-range/"
---

# 3869. 统计区间内奇妙数的数目 / Count Fancy Numbers in a Range

## 中文题目

给你两个整数 `l` 和 `r`。

如果一个整数的数位形成一个 **严格单调** 序列，即数位是 **严格递增** 或 **严格递减** 的，那么这个整数被称为 **好数**。所有一位数都被认为是好数。

如果一个整数是好数，或者它的 **数位和** 是好数，那么这个整数被称为 **奇妙数**。

返回一个整数，表示在区间 `[l, r]`（包含边界）内的奇妙数的数量。

如果一个序列中的每个元素都 **严格大于** 其前一个元素（如果存在），则该序列被称为 **严格递增**。

如果一个序列中的每个元素都 **严格小于** 其前一个元素（如果存在），则该序列被称为 **严格递减**。

**示例 1：**

**输入：** l = 8, r = 10

**输出：** 3

**解释：**

- 8 和 9 是一位数，所以它们是好数，因此也是奇妙数。
- 10 的数位为 `[1, 0]`，形成了一个严格递减的序列，所以 10 是好数，因此也是奇妙数。

因此，答案是 3。

**示例 2：**

**输入：** l = 12340, r = 12341

**输出：** 1

**解释：**

- 12340

  - 12340 不是好数，因为 `[1, 2, 3, 4, 0]` 不是严格单调的。
  - 数位和为 `1 + 2 + 3 + 4 + 0 = 10`。
  - 10 是好数，因为它的数位为 `[1, 0]`，是严格递减的。因此，12340 是奇妙数。
- 12341

  - 12341 不是好数，因为 `[1, 2, 3, 4, 1]` 不是严格单调的。
  - 数位和为 `1 + 2 + 3 + 4 + 1 = 11`。
  - 11 不是好数，因为它的数位为 `[1, 1]`，不是严格单调的。因此，12341 不是奇妙数。

因此，答案是 1。

**示例 3：**

**输入：** l = 123456788, r = 123456788

**输出：** 0

**解释：**

- 123456788 不是好数，因为它的数位不是严格单调的。
- 数位和为 `1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 8 = 44`。
- 44 不是好数，因为它的数位为 `[4, 4]`，不是严格单调的。因此，123456788 不是奇妙数。

因此，答案是 0。

**提示：**

- `1 <= l <= r <= 1015`

## English Statement

You are given two integers `l` and `r`.

An integer is called **good** if its digits form a **strictly monotone** sequence, meaning the digits are **strictly increasing** or **strictly decreasing**. All single-digit integers are considered good.

An integer is called **fancy** if it is good, or if the **sum of its digits** is good.

Return an integer representing the number of fancy integers in the range `[l, r]` (inclusive).

A sequence is said to be **strictly increasing** if each element is **strictly greater** than its previous one (if exists).

A sequence is said to be **strictly decreasing** if each element is **strictly less** than its previous one (if exists).

**Example 1:**

**Input:** l = 8, r = 10

**Output:** 3

**Explanation:**

- 8 and 9 are single-digit integers, so they are good and therefore fancy.
- 10 has digits `[1, 0]`, which form a strictly decreasing sequence, so 10 is good and thus fancy.

Therefore, the answer is 3.

**Example 2:**

**Input:** l = 12340, r = 12341

**Output:** 1

**Explanation:**

- 12340

  - 12340 is not good because `[1, 2, 3, 4, 0]` is not strictly monotone.
  - The digit sum is `1 + 2 + 3 + 4 + 0 = 10`.
  - 10 is good as it has digits `[1, 0]`, which is strictly decreasing. Therefore, 12340 is fancy.
- 12341

  - 12341 is not good because `[1, 2, 3, 4, 1]` is not strictly monotone.
  - The digit sum is `1 + 2 + 3 + 4 + 1 = 11`.
  - 11 is not good as it has digits `[1, 1]`, which is not strictly monotone. Therefore, 12341 is not fancy.

Therefore, the answer is 1.

**Example 3:**

**Input:** l = 123456788, r = 123456788

**Output:** 0

**Explanation:**

- 123456788 is not good because its digits are not strictly monotone.
- The digit sum is `1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 8 = 44`.
- 44 is not good as it has digits `[4, 4]`, which is not strictly monotone. Therefore, 123456788 is not fancy.

Therefore, the answer is 0.

**Constraints:**

- `1 <= l <= r <= 1015`

## Hints

- Precompute `goods`: all strictly increasing numbers made from digits `1-9` and all strictly decreasing numbers made from digits `0-9`, remove duplicates.
- Precompute `good_sums`: all integers in `[1, 144]` whose decimal digits are strictly increasing or strictly decreasing (single-digit counts).
- Implement digit DP `cnt(bound)` that counts numbers <= `bound` whose digit sum is in `good_sums`.
- Answer = `cnt(r) - cnt(l - 1) + count(goods in [l, r]) - count(g in goods where l <= g <= r and sum(g) in good_sums)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countFancy(self, l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countFancy(long long l, long long r) {
        
    }
};
```

---
id: "3966"
slug: "count-good-integers-in-a-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 63.262074425969914
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-good-integers-in-a-range/"
leetcode_com_url: "https://leetcode.com/problems/count-good-integers-in-a-range/"
---

# 3966. 统计范围内的好整数 / Count Good Integers in a Range

## 中文题目

给你三个整数 `l`，`r` 和 `k`。

如果一个数字中每一对 **相邻** 数位之间的 **绝对差** 都 **至多** 为 `k`，则称该数字为 **好数**。

返回在范围 `[l, r]`（包含边界）内的 **好** 整数的数量。

值 `x` 和 `y` 之间的 **绝对差** 定义为 `abs(x - y)`。

**示例 1：**

**输入：** l = 10, r = 15, k = 1

**输出：** 3

**解释：**

- 范围内的好整数有 10、11 和 12。
- 对于 10，`abs(1 - 0) = 1`。
- 对于 11，`abs(1 - 1) = 0`。
- 对于 12，`abs(1 - 2) = 1`。
- 所有这些差值都至多为 `k = 1`。因此，答案为 3。

**示例 2：**

**输入：** l = 201, r = 204, k = 2

**输出：** 2

**解释：**

- 范围内的好整数有 201 和 202。
- 对于 201，`abs(2 - 0) = 2` 且 `abs(0 - 1) = 1`。
- 对于 202，`abs(2 - 0) = 2` 且 `abs(0 - 2) = 2`。
- 因此，答案为 2。

**提示：**

- `10 <= l <= r <= 1015`
- `0 <= k <= 9`

## English Statement

You are given three integers `l`, `r` and `k`.

A number is considered **good** if the **absolute difference** between every pair of **adjacent** digits is **at most** `k`.

Return the number of **good** integers in the range `[l, r]` (inclusive).

The **absolute difference** between values `x` and `y` is defined as `abs(x - y)`.

**Example 1:**

**Input:** l = 10, r = 15, k = 1

**Output:** 3

**Explanation:**

- The good integers in the range are 10, 11, and 12.
- For 10, `abs(1 - 0) = 1`.
- For 11, `abs(1 - 1) = 0`.
- For 12, `abs(1 - 2) = 1`.
- All these differences are at most `k = 1`. Thus, the answer is 3.

**Example 2:**

**Input:** l = 201, r = 204, k = 2

**Output:** 2

**Explanation:**

- The good integers in the range are 201 and 202.
- For 201, `abs(2 - 0) = 2` and `abs(0 - 1) = 1`.
- For 202, `abs(2 - 0) = 2` and `abs(0 - 2) = 2`.
- Thus, the answer is 2.

**Constraints:**

- `10 <= l <= r <= 1015`
- `0 <= k <= 9`

## Hints

- Count good integers less than or equal to some bound `x`, then subtract the count for `l - 1` from the count for `r`.
- Use digit DP over the decimal representation of `x`.
- Keep the previous digit in the DP state, and when placing the next digit, ensure the absolute difference is at most `k`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long goodIntegers(long long l, long long r, int k) {
        
    }
};
```

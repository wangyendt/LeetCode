---
id: "3850"
slug: "count-sequences-to-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["memoization","array","math","dynamic-programming","number-theory"]
ac_rate: 53.083853083853086
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-sequences-to-k/"
leetcode_com_url: "https://leetcode.com/problems/count-sequences-to-k/"
---

# 3850. 统计结果等于 K 的序列数目 / Count Sequences to K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

从初始值 `val = 1` 开始，从左到右处理 `nums`。在每个下标 `i` 处，你必须 **恰好选择** 以下操作之一：

- 将 `val` 乘以 `nums[i]`。
- 将 `val` 除以 `nums[i]`。
- 保持 `val` 不变。

在处理完所有元素后，当且仅当 `val` 的最终有理数值 **恰好** 等于 `k` 时，才认为 `val` **等于** `k`。

返回生成 `val == k` 的 **不同** 选择序列的数量。

**注意：**除法是有理数除法（精确除法），而不是整数除法。例如，`2 / 4 = 1 / 2`。

**示例 1:**

**输入:** nums = \[2,3,2\], k = 6

**输出:** 2

**解释:**

以下 2 个不同的选择序列导致 `val == k`：

| 序列 | 对 `nums[0]` 的操作 | 对 `nums[1]` 的操作 | 对 `nums[2]` 的操作 | 最终 `val` |
| --- | --- | --- | --- | --- |
| 1 | 乘法：`val = 1 * 2 = 2` | 乘法：`val = 2 * 3 = 6` | 保持 `val` 不变 | 6 |
| 2 | 保持 `val` 不变 | 乘法：`val = 1 * 3 = 3` | 乘法：`val = 3 * 2 = 6` | 6 |

**示例 2:**

**输入:** nums = \[4,6,3\], k = 2

**输出:** 2

**解释:**

以下 2 个不同的选择序列导致 `val == k`：

| 序列 | 对 `nums[0]` 的操作 | 对 `nums[1]` 的操作 | 对 `nums[2]` 的操作 | 最终 `val` |
| --- | --- | --- | --- | --- |
| 1 | 乘法：`val = 1 * 4 = 4` | 除法：`val = 4 / 6 = 2 / 3` | 乘法：`val = (2 / 3) * 3 = 2` | 2 |
| 2 | 保持 `val` 不变 | 乘法：`val = 1 * 6 = 6` | 除法：`val = 6 / 3 = 2` | 2 |

**示例 3:**

**输入:** nums = \[1,5\], k = 1

**输出:** 3

**解释:**

以下 3 个不同的选择序列导致 `val == k`：

| 序列 | 对 `nums[0]` 的操作 | 对 `nums[1]` 的操作 | 最终 `val` |
| --- | --- | --- | --- |
| 1 | 乘法：`val = 1 * 1 = 1` | 保持 `val` 不变 | 1 |
| 2 | 除法：`val = 1 / 1 = 1` | 保持 `val` 不变 | 1 |
| 3 | 保持 `val` 不变 | 保持 `val` 不变 | 1 |

**提示:**

- `1 <= nums.length <= 19`
- `1 <= nums[i] <= 6`
- `1 <= k <= 1015`

## English Statement

You are given an integer array `nums`, and an integer `k`.

Start with an initial value `val = 1` and process `nums` from left to right. At each index `i`, you must choose **exactly one** of the following actions:

- Multiply `val` by `nums[i]`.
- Divide `val` by `nums[i]`.
- Leave `val` unchanged.

After processing all elements, `val` is considered **equal** to `k` only if its final rational value **exactly** equals `k`.

Return the count of **distinct** sequences of choices that result in `val == k`.

**Note:** Division is rational (exact), not integer division. For example, `2 / 4 = 1 / 2`.

**Example 1:**

**Input:** nums = \[2,3,2\], k = 6

**Output:** 2

**Explanation:**

The following 2 distinct sequences of choices result in `val == k`:

| Sequence | Operation on `nums[0]` | Operation on `nums[1]` | Operation on `nums[2]` | Final `val` |
| --- | --- | --- | --- | --- |
| 1 | Multiply: `val = 1 * 2 = 2` | Multiply: `val = 2 * 3 = 6` | Leave `val` unchanged | 6 |
| 2 | Leave `val` unchanged | Multiply: `val = 1 * 3 = 3` | Multiply: `val = 3 * 2 = 6` | 6 |

**Example 2:**

**Input:** nums = \[4,6,3\], k = 2

**Output:** 2

**Explanation:**

The following 2 distinct sequences of choices result in `val == k`:

| Sequence | Operation on `nums[0]` | Operation on `nums[1]` | Operation on `nums[2]` | Final `val` |
| --- | --- | --- | --- | --- |
| 1 | Multiply: `val = 1 * 4 = 4` | Divide: `val = 4 / 6 = 2 / 3` | Multiply: `val = (2 / 3) * 3 = 2` | 2 |
| 2 | Leave `val` unchanged | Multiply: `val = 1 * 6 = 6` | Divide: `val = 6 / 3 = 2` | 2 |

**Example 3:**

**Input:** nums = \[1,5\], k = 1

**Output:** 3

**Explanation:**

The following 3 distinct sequences of choices result in `val == k`:

| Sequence | Operation on `nums[0]` | Operation on `nums[1]` | Final `val` |
| --- | --- | --- | --- |
| 1 | Multiply: `val = 1 * 1 = 1` | Leave `val` unchanged | 1 |
| 2 | Divide: `val = 1 / 1 = 1` | Leave `val` unchanged | 1 |
| 3 | Leave `val` unchanged | Leave `val` unchanged | 1 |

**Constraints:**

- `1 <= nums.length <= 19`
- `1 <= nums[i] <= 6`
- `1 <= k <= 1015`

## Hints

- Represent numbers by their prime exponents as `(2^x, 3^y, 5^z)`.
- Use Dynamic Programming on the prime exponents: let `dp(idx, x, y, z)` be the number of ways to reach exponents `(x,y,z)` after processing index `idx`.
- When `idx == nums.length`, compare `(x, y, z)` to the prime exponent decomposition of `k` and count matches.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSequences(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSequences(vector<int>& nums, long long k) {
        
    }
};
```

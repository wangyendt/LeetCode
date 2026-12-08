---
id: "3867"
slug: "sum-of-gcd-of-formed-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","two-pointers","number-theory","sorting","simulation"]
ac_rate: 78.17879926592677
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-gcd-of-formed-pairs/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/"
---

# 3867. 数对的最大公约数之和 / Sum of GCD of Formed Pairs

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

构造一个数组 `prefixGcd`，其中对于每个下标 `i`：

- 令 `mxi = max(nums[0], nums[1], ..., nums[i])`。
- `prefixGcd[i] = gcd(nums[i], mxi)`。

在构造 `prefixGcd` 之后：

- 将 `prefixGcd` 按 **非递减** 顺序排序。
- 通过取 **最小的未配对** 元素和 **最大的未配对** 元素来形成数对。
- 重复此过程，直到无法再形成更多数对。
- 对于每个形成的数对，**计算** 两个元素的最大公约数 `gcd`。
- 如果 `n` 是奇数，`prefixGcd` 数组中的 **中间** 元素保持 **未配对** 状态，并应被忽略。

返回一个整数，表示所有形成数对的 **最大公约数之和**。

术语 `gcd(a, b)` 表示 `a` 和 `b` 的 **最大公约数**。

**示例 1：**

**输入：** nums = \[2,6,4\]

**输出：** 2

**解释：**

构造 `prefixGcd`：

| `i` | `nums[i]` | `mxi` | `prefixGcd[i]` |
| --- | --- | --- | --- |
| 0 | 2 | 2 | 2 |
| 1 | 6 | 6 | 6 |
| 2 | 4 | 6 | 2 |

`prefixGcd = [2, 6, 2]`。排序后形成 `[2, 2, 6]`。

将最小和最大的元素配对：`gcd(2, 6) = 2`。剩下的中间元素 2 被忽略。因此，总和为 2。

**示例 2：**

**输入：** nums = \[3,6,2,8\]

**输出：** 5

**解释：**

构造 `prefixGcd`：

| `i` | `nums[i]` | `mxi` | `prefixGcd[i]` |
| --- | --- | --- | --- |
| 0 | 3 | 3 | 3 |
| 1 | 6 | 6 | 6 |
| 2 | 2 | 6 | 2 |
| 3 | 8 | 8 | 8 |

`prefixGcd = [3, 6, 2, 8]`。排序后形成 `[2, 3, 6, 8]`。

形成数对：`gcd(2, 8) = 2` 和 `gcd(3, 6) = 3`。因此，总和为 `2 + 3 = 5`。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

Construct an array `prefixGcd` where for each index `i`:

- Let `mxi = max(nums[0], nums[1], ..., nums[i])`.
- `prefixGcd[i] = gcd(nums[i], mxi)`.

After constructing `prefixGcd`:

- Sort `prefixGcd` in **non-decreasing** order.
- Form pairs by taking the **smallest unpaired** element and the **largest unpaired** element.
- Repeat this process until no more pairs can be formed.
- For each formed pair, **compute** the `gcd` of the two elements.
- If `n` is odd, the **middle** element in the `prefixGcd` array remains **unpaired** and should be ignored.

Return an integer denoting the **sum of the GCD** values of all formed pairs.

The term `gcd(a, b)` denotes the **greatest common divisor** of `a` and `b`.

**Example 1:**

**Input:** nums = \[2,6,4\]

**Output:** 2

**Explanation:**

Construct `prefixGcd`:

| `i` | `nums[i]` | `mxi` | `prefixGcd[i]` |
| --- | --- | --- | --- |
| 0 | 2 | 2 | 2 |
| 1 | 6 | 6 | 6 |
| 2 | 4 | 6 | 2 |

`prefixGcd = [2, 6, 2]`. After sorting, it forms `[2, 2, 6]`.

Pair the smallest and largest elements: `gcd(2, 6) = 2`. The remaining middle element 2 is ignored. Thus, the sum is 2.

**Example 2:**

**Input:** nums = \[3,6,2,8\]

**Output:** 5

**Explanation:**

Construct `prefixGcd`:

| `i` | `nums[i]` | `mxi` | `prefixGcd[i]` |
| --- | --- | --- | --- |
| 0 | 3 | 3 | 3 |
| 1 | 6 | 6 | 6 |
| 2 | 2 | 6 | 2 |
| 3 | 8 | 8 | 8 |

`prefixGcd = [3, 6, 2, 8]`. After sorting, it forms `[2, 3, 6, 8]`.

Form pairs: `gcd(2, 8) = 2` and `gcd(3, 6) = 3`. Thus, the sum is `2 + 3 = 5`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 10​​​​​​​9`

## Hints

- Maintain a running prefix maximum `mxi` while iterating nums to compute `prefixGcd[i] = gcd(nums[i], mxi)`.
- Sort `prefixGcd` in non-decreasing order.
- Form pairs by combining smallest unpaired and largest unpaired elements.
- Compute gcd for each pair and sum them; ignore middle element if `n` is odd.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long gcdSum(vector<int>& nums) {
        
    }
};
```

---
id: "3883"
slug: "count-non-decreasing-arrays-with-given-digit-sums"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 54.028648164726945
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-non-decreasing-arrays-with-given-digit-sums/"
leetcode_com_url: "https://leetcode.com/problems/count-non-decreasing-arrays-with-given-digit-sums/"
---

# 3883. 统计满足数位和数组的非递减数组数目 / Count Non Decreasing Arrays With Given Digit Sums

## 中文题目

给你一个长度为 `n` 的整数数组 `digitSum`。

如果一个长度为 `n` 的数组 `arr` 满足以下条件，则认为它是 **有效** 的：

- `0 <= arr[i] <= 5000`
- 它是 **非递减** 的。
- `arr[i]` 的 **数位和** **等于** `digitSum[i]`。

返回一个整数，表示 **不同的有效数组** 的数量。由于答案可能很大，请将其对 `109 + 7` 取模后返回。

如果一个数组的每个元素都大于或等于它的前一个元素（如果存在），则称该数组是 **非递减** 的。

**示例 1：**

**输入：** digitSum = \[25,1\]

**输出：** 6

**解释：**

数位和为 25 的数字有 799、889、898、979、988 和 997。

数位和为 1 且可以出现在这些值之后同时保持数组非递减的唯一数字是 1000。

因此，有效数组为 `[799, 1000]`、`[889, 1000]`、`[898, 1000]`、`[979, 1000]`、`[988, 1000]` 和 `[997, 1000]`。

因此，答案是 6。

**示例 2：**

**输入：** digitSum = \[1\]

**输出：** 4

**解释：**

有效数组为 `[1]`、`[10]`、`[100]` 和 `[1000]`。

因此，答案是 4。

**示例 3：**

**输入：** digitSum = \[2,49,23\]

**输出：** 0

**解释：**

在范围 \[0, 5000\] 内没有数位和为 49 的整数。因此，答案是 0。

**提示：**

- `1 <= digitSum.length <= 1000`
- `0 <= digitSum[i] <= 50`

## English Statement

You are given an integer array `digitSum` of length `n`.

An array `arr` of length `n` is considered **valid** if:

- `0 <= arr[i] <= 5000`
- it is **non-decreasing**.
- the **sum of the digits** of `arr[i]` **equals** `digitSum[i]`.

Return an integer denoting the number of **distinct valid arrays**. Since the answer may be large, return it modulo `109 + 7`.

An array is said to be **non-decreasing** if each element is greater than or equal to the previous element, if it exists.

**Example 1:**

**Input:** digitSum = \[25,1\]

**Output:** 6

**Explanation:**

Numbers whose sum of digits is 25 are 799, 889, 898, 979, 988, and 997.

The only number whose sum of digits is 1 that can appear after these values while keeping the array non-decreasing is 1000.

Thus, the valid arrays are `[799, 1000]`, `[889, 1000]`, `[898, 1000]`, `[979, 1000]`, `[988, 1000]`, and `[997, 1000]`.

Hence, the answer is 6.

**Example 2:**

**Input:** digitSum = \[1\]

**Output:** 4

**Explanation:**

The valid arrays are `[1]`, `[10]`, `[100]`, and `[1000]`.

Thus, the answer is 4.

**Example 3:**

**Input:** digitSum = \[2,49,23\]

**Output:** 0

**Explanation:**

There is no integer in the range \[0, 5000\] whose sum of digits is 49. Thus, the answer is 0.

**Constraints:**

- `1 <= digitSum.length <= 1000`
- `0 <= digitSum[i] <= 50`

## Hints

- Use dynamic programming
- Group every number from 0 to 5000 by its digit sum into sorted vectors once.
- `dp[j]` holds the number of ways ending exactly at the j-th candidate for the current position.
- Build prefix sums on the previous `dp`, then use `upper_bound` on the sorted previous list to count all values <= current.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countArrays(self, digitSum: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countArrays(vector<int>& digitSum) {
        
    }
};
```

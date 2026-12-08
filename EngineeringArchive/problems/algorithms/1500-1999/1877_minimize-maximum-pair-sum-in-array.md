---
id: "1877"
slug: "minimize-maximum-pair-sum-in-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","sorting"]
ac_rate: 81.47150721618807
likes: 146
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimize-maximum-pair-sum-in-array/"
leetcode_com_url: "https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/"
---

# 1877. 数组中最大数对和的最小值 / Minimize Maximum Pair Sum in Array

## 中文题目

一对元素 `(a,b)` 的 **数对和** 等于 `a + b`。**最大数对和** 是所有数对中最大的 **数对和**。

- 例如，如果有数对 `(1,5)`、`(2,3)` 和 `(4,4)`，那么 **最大数对和** 为 `max(1+5, 2+3, 4+4) = max(6, 5, 8) = 8`。

给你一个长度为 **偶数** `n` 的数组 `nums`，请你将 `nums` 中的元素分成 `n / 2` 个数对，使得：

- `nums` 中的每个元素 **恰好属于一个** 数对，并且
- **最大数对和** 尽可能**小**。

请你返回最优配对方案下 **最大数对和** 的最小值。

**示例 1：**

```
输入：nums = [3,5,2,3]
输出：7
解释：可以将元素分成数对 (3,3) 和 (5,2)。
最大数对和为 max(3+3, 5+2) = max(6, 7) = 7。
```

**示例 2：**

```
输入：nums = [3,5,4,2,4,6]
输出：8
解释：可以将元素分成数对 (3,5)、(4,4) 和 (6,2)。
最大数对和为 max(3+5, 4+4, 6+2) = max(8, 8, 8) = 8。
```

**提示：**

- `n == nums.length`
- `2 <= n <= 105`
- `n` 是 **偶数**。
- `1 <= nums[i] <= 105`

## English Statement

The **pair sum** of a pair `(a,b)` is equal to `a + b`. The **maximum pair sum** is the largest **pair sum** in a list of pairs.

- For example, if we have pairs `(1,5)`, `(2,3)`, and `(4,4)`, the **maximum pair sum** would be `max(1+5, 2+3, 4+4) = max(6, 5, 8) = 8`.

Given an array `nums` of **even** length `n`, pair up the elements of `nums` into `n / 2` pairs such that:

- Each element of `nums` is in **exactly one** pair, and
- The **maximum pair sum** is **minimized**.

Return *the minimized **maximum pair sum** after optimally pairing up the elements*.

**Example 1:**

```
Input: nums = [3,5,2,3]
Output: 7
Explanation: The elements can be paired up into pairs (3,3) and (5,2).
The maximum pair sum is max(3+3, 5+2) = max(6, 7) = 7.
```

**Example 2:**

```
Input: nums = [3,5,4,2,4,6]
Output: 8
Explanation: The elements can be paired up into pairs (3,5), (4,4), and (6,2).
The maximum pair sum is max(3+5, 4+4, 6+2) = max(8, 8, 8) = 8.
```

**Constraints:**

- `n == nums.length`
- `2 <= n <= 105`
- `n` is **even**.
- `1 <= nums[i] <= 105`

## Hints

- Would sorting help find the optimal order?
- Given a specific element, how would you minimize its specific pairwise sum?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minPairSum(vector<int>& nums) {
        
    }
};
```

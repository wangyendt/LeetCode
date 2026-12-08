---
id: "3759"
slug: "count-elements-with-at-least-k-greater-values"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","divide-and-conquer","quickselect","sorting"]
ac_rate: 35.83077513430545
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-elements-with-at-least-k-greater-values/"
leetcode_com_url: "https://leetcode.com/problems/count-elements-with-at-least-k-greater-values/"
---

# 3759. 统计合格元素的数目 / Count Elements With at Least K Greater Values

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

如果数组 `nums` 中的某个元素满足以下条件，则称其为 **合格元素**：存在 **至少** `k` 个元素 **严格大于** 它。

返回一个整数，表示数组 `nums` 中合格元素的总数。

**示例 1：**

**输入：** nums = \[3,1,2\], k = 1

**输出：** 2

**解释：**

元素 1 和 2 均有至少 `k = 1` 个元素大于它们。  
 没有元素比 3 更大。因此答案是 2。

**示例 2：**

**输入：** nums = \[5,5,5\], k = 2

**输出：** 0

**解释：**

由于所有元素都等于 5，没有任何元素比其他元素大。因此答案是 0。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k < n`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

An element in `nums` is said to be **qualified** if there exist **at least** `k` elements in the array that are **strictly greater** than it.

Return an integer denoting the total number of qualified elements in `nums`.

**Example 1:**

**Input:** nums = \[3,1,2\], k = 1

**Output:** 2

**Explanation:**

The elements 1 and 2 each have at least `k = 1` element greater than themselves.  
 ​​​​​​​No element is greater than 3. Therefore, the answer is 2.

**Example 2:**

**Input:** nums = \[5,5,5\], k = 2

**Output:** 0

**Explanation:**

Since all elements are equal to 5, no element is greater than the other. Therefore, the answer is 0.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `0 <= k < n`

## Hints

- Sort `nums`, build distinct `values` and `count`.
- For each `val`: find `upper_bound`, compute `greater = n - upper_bound_idx`; if `greater >= k` add `count[val]` to `ans`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countElements(vector<int>& nums, int k) {
        
    }
};
```

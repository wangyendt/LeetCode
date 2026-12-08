---
id: "3684"
slug: "maximize-sum-of-at-most-k-distinct-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting"]
ac_rate: 72.36325871220863
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-sum-of-at-most-k-distinct-elements/"
leetcode_com_url: "https://leetcode.com/problems/maximize-sum-of-at-most-k-distinct-elements/"
---

# 3684. 至多 K 个不同元素的最大和 / Maximize Sum of At Most K Distinct Elements

## 中文题目

给你一个 **正整数** 数组 `nums` 和一个整数 `k`。

从 `nums` 中选择最多 `k` 个元素，使它们的和最大化。但是，所选的数字必须 **互不相同** 。

返回一个包含所选数字的数组，数组中的元素按 **严格递减** 顺序排序。

**示例 1：**

**输入：** nums = \[84,93,100,77,90\], k = 3

**输出：** \[100,93,90\]

**解释：**

最大和为 283，可以通过选择 93、100 和 90 实现。将它们按严格递减顺序排列，得到 `[100, 93, 90]`。

**示例 2：**

**输入：** nums = \[84,93,100,77,93\], k = 3

**输出：** \[100,93,84\]

**解释：**

最大和为 277，可以通过选择 84、93 和 100 实现。将它们按严格递减顺序排列，得到 `[100, 93, 84]`。不能选择 93、100 和另一个 93，因为所选数字必须互不相同。

**示例 3：**

**输入：** nums = \[1,1,1,2,2,2\], k = 6

**输出：** \[2,1\]

**解释：**

最大和为 3，可以通过选择 1 和 2 实现。将它们按严格递减顺序排列，得到 `[2, 1]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`
- `1 <= k <= nums.length`

## English Statement

You are given a **positive** integer array `nums` and an integer `k`.

Choose at most `k` elements from `nums` so that their sum is maximized. However, the chosen numbers must be **distinct**.

Return an array containing the chosen numbers in **strictly descending** order.

**Example 1:**

**Input:** nums = \[84,93,100,77,90\], k = 3

**Output:** \[100,93,90\]

**Explanation:**

The maximum sum is 283, which is attained by choosing 93, 100 and 90. We rearrange them in strictly descending order as `[100, 93, 90]`.

**Example 2:**

**Input:** nums = \[84,93,100,77,93\], k = 3

**Output:** \[100,93,84\]

**Explanation:**

The maximum sum is 277, which is attained by choosing 84, 93 and 100. We rearrange them in strictly descending order as `[100, 93, 84]`. We cannot choose 93, 100 and 93 because the chosen numbers must be distinct.

**Example 3:**

**Input:** nums = \[1,1,1,2,2,2\], k = 6

**Output:** \[2,1\]

**Explanation:**

The maximum sum is 3, which is attained by choosing 1 and 2. We rearrange them in strictly descending order as `[2, 1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 109`
- `1 <= k <= nums.length`

## Hints

- Use a set to dedupe then sort descending and pick top `k`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxKDistinct(vector<int>& nums, int k) {
        
    }
};
```

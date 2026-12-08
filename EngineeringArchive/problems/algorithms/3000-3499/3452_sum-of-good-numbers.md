---
id: "3452"
slug: "sum-of-good-numbers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 79.47655808698927
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-good-numbers/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-good-numbers/"
---

# 3452. 好数字之和 / Sum of Good Numbers

## 中文题目

给定一个整数数组 `nums` 和一个整数 `k`，如果元素 `nums[i]` **严格** 大于下标 `i - k` 和 `i + k` 处的元素（如果这些元素存在），则该元素 `nums[i]` 被认为是 **好** 的。如果这两个下标都不存在，那么 `nums[i]` 仍然被认为是 **好** 的。

返回数组中所有 **好** 元素的 **和**。

**示例 1：**

**输入：** nums = \[1,3,2,1,5,4\], k = 2

**输出：** 12

**解释：**

好的数字包括 `nums[1] = 3`，`nums[4] = 5` 和 `nums[5] = 4`，因为它们严格大于下标 `i - k` 和 `i + k` 处的数字。

**示例 2：**

**输入：** nums = \[2,1\], k = 1

**输出：** 2

**解释：**

唯一的好数字是 `nums[0] = 2`，因为它严格大于 `nums[1]`。

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`
- `1 <= k <= floor(nums.length / 2)`

## English Statement

Given an array of integers `nums` and an integer `k`, an element `nums[i]` is considered **good** if it is **strictly** greater than the elements at indices `i - k` and `i + k` (if those indices exist). If neither of these indices *exists*, `nums[i]` is still considered **good**.

Return the **sum** of all the **good** elements in the array.

**Example 1:**

**Input:** nums = \[1,3,2,1,5,4\], k = 2

**Output:** 12

**Explanation:**

The good numbers are `nums[1] = 3`, `nums[4] = 5`, and `nums[5] = 4` because they are strictly greater than the numbers at indices `i - k` and `i + k`.

**Example 2:**

**Input:** nums = \[2,1\], k = 1

**Output:** 2

**Explanation:**

The only good number is `nums[0] = 2` because it is strictly greater than `nums[1]`.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`
- `1 <= k <= floor(nums.length / 2)`

## Hints

- For each index, check if `nums[i]` is strictly greater than `nums[i - k]` and `nums[i + k]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumOfGoodNumbers(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfGoodNumbers(vector<int>& nums, int k) {
        
    }
};
```

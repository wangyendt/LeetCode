---
id: "414"
slug: "third-maximum-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 41.53862074675056
likes: 507
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/third-maximum-number/"
leetcode_com_url: "https://leetcode.com/problems/third-maximum-number/"
---

# 414. 第三大的数 / Third Maximum Number

## 中文题目

给定一个整数数组 `nums`。

返回此数组中 **第三大的数** 。如果不存在，则返回数组中 **最大** 的数。

**示例 1：**

```
输入：[3, 2, 1]
输出：1
解释：第三大的数是 1 。
```

**示例 2：**

```
输入：[1, 2]
输出：2
解释：第三大的数不存在, 所以返回最大的数 2 。
```

**示例 3：**

```
输入：[2, 2, 3, 1]
输出：1
解释：注意，要求返回第三大的数，是指在所有不同数字中排第三大的数。
此例中存在两个值为 2 的数，它们都排第二。在所有不同数字中排第三大的数为 1 。
```

**提示：**

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

**进阶：**你能设计一个时间复杂度 `O(n)` 的解决方案吗？

## English Statement

You are given an integer array `nums`.

Return the **third distinct maximum** number in this array. If the third **maximum** does not exist, return the **maximum** number.

**Example 1:**

```
Input: nums = [3,2,1]
Output: 1
Explanation:
The first distinct maximum is 3.
The second distinct maximum is 2.
The third distinct maximum is 1.
```

**Example 2:**

```
Input: nums = [1,2]
Output: 2
Explanation:
The first distinct maximum is 2.
The second distinct maximum is 1.
The third distinct maximum does not exist, so the maximum (2) is returned instead.
```

**Example 3:**

```
Input: nums = [2,2,3,1]
Output: 1
Explanation:
The first distinct maximum is 3.
The second distinct maximum is 2 (both 2's are counted together since they have the same value).
The third distinct maximum is 1.
```

**Constraints:**

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

**Follow up:** Can you find an `O(n)` solution?

## Hints

_No hints available._

## Similar Questions

- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [既不是最小值也不是最大值](https://leetcode.cn/problems/neither-minimum-nor-maximum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int thirdMax(vector<int>& nums) {
        
    }
};
```

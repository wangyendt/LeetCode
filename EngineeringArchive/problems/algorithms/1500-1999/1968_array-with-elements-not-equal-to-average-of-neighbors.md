---
id: "1968"
slug: "array-with-elements-not-equal-to-average-of-neighbors"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 43.45902270103886
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/array-with-elements-not-equal-to-average-of-neighbors/"
leetcode_com_url: "https://leetcode.com/problems/array-with-elements-not-equal-to-average-of-neighbors/"
---

# 1968. 构造元素不等于两相邻元素平均值的数组 / Array With Elements Not Equal to Average of Neighbors

## 中文题目

给你一个 **下标从 0 开始** 的数组 `nums` ，数组由若干 **互不相同的** 整数组成。你打算重新排列数组中的元素以满足：重排后，数组中的每个元素都 **不等于** 其两侧相邻元素的 **平均值** 。

更公式化的说法是，重新排列的数组应当满足这一属性：对于范围 `1 <= i < nums.length - 1` 中的每个 `i` ，`(nums[i-1] + nums[i+1]) / 2` **不等于** `nums[i]` 均成立 。

返回满足题意的任一重排结果。

**示例 1：**

```
输入：nums = [1,2,3,4,5]
输出：[1,2,4,5,3]
解释：
i=1, nums[i] = 2, 两相邻元素平均值为 (1+4) / 2 = 2.5
i=2, nums[i] = 4, 两相邻元素平均值为 (2+5) / 2 = 3.5
i=3, nums[i] = 5, 两相邻元素平均值为 (4+3) / 2 = 3.5
```

**示例 2：**

```
输入：nums = [6,2,0,9,7]
输出：[9,7,6,2,0]
解释：
i=1, nums[i] = 7, 两相邻元素平均值为 (9+6) / 2 = 7.5
i=2, nums[i] = 6, 两相邻元素平均值为 (7+2) / 2 = 4.5
i=3, nums[i] = 2, 两相邻元素平均值为 (6+0) / 2 = 3
```

**提示：**

- `3 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given a **0-indexed** array `nums` of **distinct** integers. You want to rearrange the elements in the array such that every element in the rearranged array is **not** equal to the **average** of its neighbors.

More formally, the rearranged array should have the property such that for every `i` in the range `1 <= i < nums.length - 1`, `(nums[i-1] + nums[i+1]) / 2` is **not** equal to `nums[i]`.

Return ***any** rearrangement of* `nums` *that meets the requirements*.

**Example 1:**

```
Input: nums = [1,2,3,4,5]
Output: [1,2,4,5,3]
Explanation:
When i=1, nums[i] = 2, and the average of its neighbors is (1+4) / 2 = 2.5.
When i=2, nums[i] = 4, and the average of its neighbors is (2+5) / 2 = 3.5.
When i=3, nums[i] = 5, and the average of its neighbors is (4+3) / 2 = 3.5.
```

**Example 2:**

```
Input: nums = [6,2,0,9,7]
Output: [9,7,6,2,0]
Explanation:
When i=1, nums[i] = 7, and the average of its neighbors is (9+6) / 2 = 7.5.
When i=2, nums[i] = 6, and the average of its neighbors is (7+2) / 2 = 4.5.
When i=3, nums[i] = 2, and the average of its neighbors is (6+0) / 2 = 3.
Note that the original array [6,2,0,9,7] also satisfies the conditions.
```

**Constraints:**

- `3 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- A number can be the average of its neighbors if one neighbor is smaller than the number and the other is greater than the number.
- We can put numbers smaller than the median on odd indices and the rest on even indices.

## Similar Questions

- [摆动排序](https://leetcode.cn/problems/wiggle-sort/) (Medium)
- [摆动排序 II](https://leetcode.cn/problems/wiggle-sort-ii/) (Medium)
- [设计相邻元素求和服务](https://leetcode.cn/problems/design-neighbor-sum-service/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> rearrangeArray(vector<int>& nums) {
        
    }
};
```

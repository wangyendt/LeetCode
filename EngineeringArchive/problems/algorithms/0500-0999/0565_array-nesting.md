---
id: "565"
slug: "array-nesting"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","array"]
ac_rate: 62.450881009601694
likes: 350
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/array-nesting/"
leetcode_com_url: "https://leetcode.com/problems/array-nesting/"
---

# 565. 数组嵌套 / Array Nesting

## 中文题目

索引从`0`开始长度为`N`的数组`A`，包含`0`到`N - 1`的所有整数。找到最大的集合`S`并返回其大小，其中 `S[i] = {A[i], A[A[i]], A[A[A[i]]], ... }`且遵守以下的规则。

假设选择索引为`i`的元素`A[i]`为`S`的第一个元素，`S`的下一个元素应该是`A[A[i]]`，之后是`A[A[A[i]]]...` 以此类推，不断添加直到`S`出现重复的元素。

**示例 1:**

```
输入: A = [5,4,0,3,1,6,2]
输出: 4
解释: 
A[0] = 5, A[1] = 4, A[2] = 0, A[3] = 3, A[4] = 1, A[5] = 6, A[6] = 2.

其中一种最长的 S[K]:
S[0] = {A[0], A[5], A[6], A[2]} = {5, 6, 2, 0}
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < nums.length`
- `A`中不含有重复的元素。

## English Statement

You are given an integer array `nums` of length `n` where `nums` is a permutation of the numbers in the range `[0, n - 1]`.

You should build a set `s[k] = {nums[k], nums[nums[k]], nums[nums[nums[k]]], ... }` subjected to the following rule:

- The first element in `s[k]` starts with the selection of the element `nums[k]` of `index = k`.
- The next element in `s[k]` should be `nums[nums[k]]`, and then `nums[nums[nums[k]]]`, and so on.
- We stop adding right before a duplicate element occurs in `s[k]`.

Return *the longest length of a set* `s[k]`.

**Example 1:**

```
Input: nums = [5,4,0,3,1,6,2]
Output: 4
Explanation: 
nums[0] = 5, nums[1] = 4, nums[2] = 0, nums[3] = 3, nums[4] = 1, nums[5] = 6, nums[6] = 2.
One of the longest sets s[k]:
s[0] = {nums[0], nums[5], nums[6], nums[2]} = {5, 6, 2, 0}
```

**Example 2:**

```
Input: nums = [0,1,2]
Output: 1
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < nums.length`
- All the values of `nums` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [嵌套列表加权和](https://leetcode.cn/problems/nested-list-weight-sum/) (Medium)
- [扁平化嵌套列表迭代器](https://leetcode.cn/problems/flatten-nested-list-iterator/) (Medium)
- [嵌套列表加权和 II](https://leetcode.cn/problems/nested-list-weight-sum-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def arrayNesting(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int arrayNesting(vector<int>& nums) {
        
    }
};
```

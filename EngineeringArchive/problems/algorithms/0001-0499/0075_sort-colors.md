---
id: "75"
slug: "sort-colors"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","bubble-sort","sorting","quicksort"]
ac_rate: 63.91187184807302
likes: 2137
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sort-colors/"
leetcode_com_url: "https://leetcode.com/problems/sort-colors/"
---

# 75. 颜色分类 / Sort Colors

## 中文题目

给定一个包含红色、白色和蓝色、共 `n` 个元素的数组 `nums` ，**[原地](https://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95)** 对它们进行排序，使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。

我们使用整数 0、 1 和 2 分别表示红色、白色和蓝色。

必须在不使用库内置的 sort 函数的情况下解决这个问题。

**示例 1：**

**输入：**nums = \[2,0,2,1,1,0\]

**输出：**\[0,0,1,1,2,2\]

**解释：**

该数组包含两个 0、两个 1 和两个 2。将它们原地排序后，所有 0 排在最前面，接着是所有 1，最后是所有 2。

**示例 2：**

**输入：**nums = \[2,0,1\]

**输出：**\[0,1,2\]

**解释：**

数组中有且仅有一个 0、一个 1 和一个 2，按 0、1、2 的顺序原地排列。

**提示：**

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i]` 为 0、1 或 2

**进阶：**

- 你能想出一个仅使用常数空间的一趟扫描算法吗？

## English Statement

You are given an array `nums` with `n` objects colored red, white, or blue, sort them **[in-place](https://en.wikipedia.org/wiki/In-place_algorithm)** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

**Example 1:**

**Input:** nums = \[2,0,2,1,1,0\]

**Output:** \[0,0,1,1,2,2\]

**Explanation:**

The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

**Example 2:**

**Input:** nums = \[2,0,1\]

**Output:** \[0,1,2\]

**Explanation:**

The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

**Constraints:**

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i]` is either 0, 1, or 2.

**Follow up:** Could you come up with a one-pass algorithm using only constant extra space?

## Hints

- A rather straight forward solution is a two-pass algorithm using counting sort.
- Iterate the array counting number of 0's, 1's, and 2's.
- Overwrite array with the total number of 0's, then 1's and followed by 2's.

## Similar Questions

- [排序链表](https://leetcode.cn/problems/sort-list/) (Medium)
- [摆动排序](https://leetcode.cn/problems/wiggle-sort/) (Medium)
- [摆动排序 II](https://leetcode.cn/problems/wiggle-sort-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void sortColors(vector<int>& nums) {
        
    }
};
```

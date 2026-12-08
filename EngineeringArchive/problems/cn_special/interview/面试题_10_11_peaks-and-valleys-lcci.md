---
id: "面试题 10.11"
slug: "peaks-and-valleys-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["greedy","array","sorting"]
ac_rate: 66.80788424945248
likes: 64
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/peaks-and-valleys-lcci/"
leetcode_com_url: "https://leetcode.com/problems/peaks-and-valleys-lcci/"
---

# 面试题 10.11. 峰与谷 / Peaks and Valleys LCCI

## 中文题目

在一个整数数组中，“峰”是大于或等于相邻整数的元素，相应地，“谷”是小于或等于相邻整数的元素。例如，在数组{5, 8, 4, 2, 3, 4, 6}中，{8, 6}是峰， {5, 2}是谷。现在给定一个整数数组，将该数组按峰与谷的交替顺序排序。

**示例：**

```
输入：[5, 3, 1, 2, 3]
输出：[5, 1, 3, 2, 3]
```

**提示：**

- `nums.length <= 10000`

## English Statement

In an array of integers, a "peak" is an element which is greater than or equal to the adjacent integers and a "valley" is an element which is less than or equal to the adjacent inte­gers. For example, in the array {5, 8, 4, 2, 3, 4, 6}, {8, 6} are peaks and {5, 2} are valleys. Given an array of integers, sort the array into an alternating sequence of peaks and valleys.

**Example:**

```
Input: [5, 3, 1, 2, 3]
Output: [5, 1, 3, 2, 3]
```

**Note:**

- `nums.length <= 10000`

## Hints

- 假设数组按升序排序。有什么办法可以把它调整为交替的高峰和低谷？
- 尝试遍历排序的数组。你可以交换元素直到将数组调整好吗？
- 请注意，如果确保山峰位置正确，那么山谷也会在正确位置。因此，对数组x的迭代可以跳过每一个其他元素。
- 你是否一定要对数组进行排序？你可以用一个未排序的数组来做到这一点吗？
- 假设你有{0, 1, 2}三个元素的序列，以任意顺序排列。写出这些元素所有可能的排列，以及如何把它们变成1是波峰的形式。
- 重新访问你刚才写出的{0, 1, 2}序列。想象一下有元素在最左边的元素之前。你能确保交换元素的方式不会使数组的前一部分失效吗？
- 你应该可以设计一个O(n) 的算法。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void wiggleSort(vector<int>& nums) {
        
    }
};
```

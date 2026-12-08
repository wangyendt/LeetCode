---
id: "面试题 17.14"
slug: "smallest-k-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","divide-and-conquer","quickselect","sorting","heap-priority-queue"]
ac_rate: 56.61808246925882
likes: 257
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-k-lcci/"
leetcode_com_url: "https://leetcode.com/problems/smallest-k-lcci/"
---

# 面试题 17.14. 最小K个数 / Smallest K LCCI

## 中文题目

设计一个算法，找出数组中最小的k个数。以任意顺序返回这k个数均可。

**示例：**

```
输入： arr = [1,3,5,7,2,4,6,8], k = 4
输出： [1,2,3,4]
```

**提示：**

- `0 <= len(arr) <= 100000`
- `0 <= k <= min(100000, len(arr))`

## English Statement

Design an algorithm to find the smallest K numbers in an array.

**Example:**

```
Input:  arr = [1,3,5,7,2,4,6,8], k = 4
Output:  [1,2,3,4]
```

**Note:**

- `0 <= len(arr) <= 100000`
- `0 <= k <= min(100000, len(arr))`

## Hints

- 实际上有几种方法。动脑筋想一想。从简单的方法开始也没问题。
- 考虑以某种方式重新组织数据或者使用其他数据结构。
- 你能把这些数字排序吗?
- 使用堆或某种树怎么样?
- 如果你选了一个任意的元素，那么需要多长时间才能算出它的元素的排序（比它大或比它小的元素的个数）?
- 如果你选择一个任意的元素，平均来说，就会得到一个在第50百分位数附近的元素（一半的元素比它大，一半的元素比它小）。如果反复这样做呢?
- 回想一下前面的提示，特别是与快速排序相关的提示。
- 如果当你选择一个元素时，你交换周围的元素（就像在快速排序中所做的那样），使它所有下方的元素都位于上方的元素之前，那会怎么样？如果你重复做这个，能找到最小的一百万个数吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestK(self, arr: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> smallestK(vector<int>& arr, int k) {
        
    }
};
```

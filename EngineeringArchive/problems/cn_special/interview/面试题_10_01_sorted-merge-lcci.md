---
id: "面试题 10.01"
slug: "sorted-merge-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["array","two-pointers","sorting"]
ac_rate: 56.24234516460589
likes: 191
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sorted-merge-lcci/"
leetcode_com_url: "https://leetcode.com/problems/sorted-merge-lcci/"
---

# 面试题 10.01. 合并排序的数组 / Sorted Merge LCCI

## 中文题目

给定两个排序后的数组 A 和 B，其中 A 的末端有足够的缓冲空间容纳 B。 编写一个方法，将 B 合并入 A 并排序。

初始化 A 和 B 的元素数量分别为 *m* 和 *n*。

**示例：**

```
输入：
A = [1,2,3,0,0,0], m = 3
B = [2,5,6],       n = 3

输出： [1,2,2,3,5,6]
```

**说明：**

- `A.length == n + m`

## English Statement

You are given two sorted arrays, A and B, where A has a large enough buffer at the end to hold B. Write a method to merge B into A in sorted order.

Initially the number of elements in A and B are *m* and *n* respectively.

**Example:**

```
Input:
A = [1,2,3,0,0,0], m = 3
B = [2,5,6],       n = 3

Output: [1,2,2,3,5,6]
```

**Note:**

- `A.length == n + m`

## Hints

- 尝试从数组的末端向前端移动。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def merge(self, A: List[int], m: int, B: List[int], n: int) -> None:
        """
        Do not return anything, modify A in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void merge(vector<int>& A, int m, vector<int>& B, int n) {
        
    }
};
```

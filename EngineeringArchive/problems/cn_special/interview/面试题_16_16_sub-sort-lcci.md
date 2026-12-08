---
id: "面试题 16.16"
slug: "sub-sort-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["stack","greedy","array","two-pointers","sorting","monotonic-stack"]
ac_rate: 46.22596558103033
likes: 137
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sub-sort-lcci/"
leetcode_com_url: "https://leetcode.com/problems/sub-sort-lcci/"
---

# 面试题 16.16. 部分排序 / Sub Sort LCCI

## 中文题目

给定一个整数数组，编写一个函数，找出索引`m`和`n`，只要将索引区间`[m,n]`的元素排好序，整个数组就是有序的。注意：`n-m`尽量最小，也就是说，找出符合条件的最短序列。函数返回值为`[m,n]`，若不存在这样的`m`和`n`（例如整个数组是有序的），请返回`[-1,-1]`。

**示例：**

```
输入： [1,2,4,7,10,11,7,12,6,7,16,18,19]
输出： [3,9]
```

**提示：**

- `0 <= len(array) <= 1000000`

## English Statement

Given an array of integers, write a method to find indices m and n such that if you sorted elements m through n, the entire array would be sorted. Minimize `n - m` (that is, find the smallest such sequence).

Return `[m,n]`. If there are no such m and n (e.g. the array is already sorted), return \[-1, -1\].

**Example:**

```
Input:  [1,2,4,7,10,11,7,12,6,7,16,18,19]
Output:  [3,9]
```

**Note:**

- `0 <= len(array) <= 1000000`

## Hints

- 在开始和结束时知道最长的排序序列会有帮助吗？
- 我们可以把这个数组分成3个子数组：LEFT、MIDDLE和RIGHT。LEFT和RIGHT都是有序的。MIDDLE的元素顺序是任意的。我们需要展开MIDDLE，直到可以对这些元素排序并使整个数组有序。
- 考虑3个子数组：LEFT、MIDDLE和RIGHT。只关注这个问题：是否可以排序MIDDLE以使整个数组有序？如何进行验证？
- 为了能够对MIDDLE进行排序并对整个数组进行排序，需要MAX(LEFT) <= MIN(MIDDLE, RIGHT)和MAX(LEFT, MIDDLE) <= MIN(RIGHT)。
- 你能把中间部分展开直到满足前面的条件吗？
- 你应该能在O(N)时间内解出来。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def subSort(self, array: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> subSort(vector<int>& array) {
        
    }
};
```

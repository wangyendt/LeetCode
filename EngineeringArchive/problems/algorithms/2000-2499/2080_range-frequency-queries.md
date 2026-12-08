---
id: "2080"
slug: "range-frequency-queries"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","segment-tree","array","hash-table","binary-search"]
ac_rate: 45.19814806948987
likes: 152
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/range-frequency-queries/"
leetcode_com_url: "https://leetcode.com/problems/range-frequency-queries/"
---

# 2080. 区间内查询数字的频率 / Range Frequency Queries

## 中文题目

请你设计一个数据结构，它能求出给定子数组内一个给定值的 **频率** 。

子数组中一个值的 **频率** 指的是这个子数组中这个值的出现次数。

请你实现 `RangeFreqQuery` 类：

- `RangeFreqQuery(int[] arr)` 用下标从 **0** 开始的整数数组 `arr` 构造一个类的实例。
- `int query(int left, int right, int value)` 返回子数组 `arr[left...right]` 中 `value` 的 **频率** 。

一个 **子数组** 指的是数组中一段连续的元素。`arr[left...right]` 指的是 `nums` 中包含下标 `left` 和 `right` **在内** 的中间一段连续元素。

**示例 1：**

```
输入：
["RangeFreqQuery", "query", "query"]
[[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]]
输出：
[null, 1, 2]

解释：
RangeFreqQuery rangeFreqQuery = new RangeFreqQuery([12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]);
rangeFreqQuery.query(1, 2, 4); // 返回 1 。4 在子数组 [33, 4] 中出现 1 次。
rangeFreqQuery.query(0, 11, 33); // 返回 2 。33 在整个子数组中出现 2 次。
```

**提示：**

- `1 <= arr.length <= 105`
- `1 <= arr[i], value <= 104`
- `0 <= left <= right < arr.length`
- 调用 `query` 不超过 `105` 次。

## English Statement

Design a data structure to find the **frequency** of a given value in a given subarray.

The **frequency** of a value in a subarray is the number of occurrences of that value in the subarray.

Implement the `RangeFreqQuery` class:

- `RangeFreqQuery(int[] arr)` Constructs an instance of the class with the given **0-indexed** integer array `arr`.
- `int query(int left, int right, int value)` Returns the **frequency** of `value` in the subarray `arr[left...right]`.

A **subarray** is a contiguous sequence of elements within an array. `arr[left...right]` denotes the subarray that contains the elements of `nums` between indices `left` and `right` (**inclusive**).

**Example 1:**

```
Input
["RangeFreqQuery", "query", "query"]
[[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]]
Output
[null, 1, 2]

Explanation
RangeFreqQuery rangeFreqQuery = new RangeFreqQuery([12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]);
rangeFreqQuery.query(1, 2, 4); // return 1. The value 4 occurs 1 time in the subarray [33, 4]
rangeFreqQuery.query(0, 11, 33); // return 2. The value 33 occurs 2 times in the whole array.
```

**Constraints:**

- `1 <= arr.length <= 105`
- `1 <= arr[i], value <= 104`
- `0 <= left <= right < arr.length`
- At most `105` calls will be made to `query`

## Hints

- The queries must be answered efficiently to avoid time limit exceeded verdict.
- Store the elements of the array in a data structure that helps answering the queries efficiently.
- Use a hash table that stored for each value, the indices where that value appeared.
- Use binary search over the indices of a value to find its range frequency.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class RangeFreqQuery:

    def __init__(self, arr: list[int]):
        

    def query(self, left: int, right: int, value: int) -> int:
        


# Your RangeFreqQuery object will be instantiated and called as such:
# obj = RangeFreqQuery(arr)
# param_1 = obj.query(left,right,value)
```

## C++ Starter Code

```cpp
class RangeFreqQuery {
public:
    RangeFreqQuery(vector<int>& arr) {
        
    }
    
    int query(int left, int right, int value) {
        
    }
};

/**
 * Your RangeFreqQuery object will be instantiated and called as such:
 * RangeFreqQuery* obj = new RangeFreqQuery(arr);
 * int param_1 = obj->query(left,right,value);
 */
```

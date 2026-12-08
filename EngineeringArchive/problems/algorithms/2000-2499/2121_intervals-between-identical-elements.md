---
id: "2121"
slug: "intervals-between-identical-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 41.44093567251462
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/intervals-between-identical-elements/"
leetcode_com_url: "https://leetcode.com/problems/intervals-between-identical-elements/"
---

# 2121. 相同元素的间隔之和 / Intervals Between Identical Elements

## 中文题目

给你一个下标从 **0** 开始、由 `n` 个整数组成的数组 `arr` 。

`arr` 中两个元素的 **间隔** 定义为它们下标之间的 **绝对差** 。更正式地，`arr[i]` 和 `arr[j]` 之间的间隔是 `|i - j|` 。

返回一个长度为 `n` 的数组 `intervals` ，其中 `intervals[i]` 是 `arr[i]` 和 `arr` 中每个相同元素（与 `arr[i]` 的值相同）的 **间隔之和** *。*

**注意：**`|x|` 是 `x` 的绝对值。

**示例 1：**

```
输入：arr = [2,1,3,1,2,3,3]
输出：[4,2,7,2,4,4,5]
解释：
- 下标 0 ：另一个 2 在下标 4 ，|0 - 4| = 4
- 下标 1 ：另一个 1 在下标 3 ，|1 - 3| = 2
- 下标 2 ：另两个 3 在下标 5 和 6 ，|2 - 5| + |2 - 6| = 7
- 下标 3 ：另一个 1 在下标 1 ，|3 - 1| = 2
- 下标 4 ：另一个 2 在下标 0 ，|4 - 0| = 4
- 下标 5 ：另两个 3 在下标 2 和 6 ，|5 - 2| + |5 - 6| = 4
- 下标 6 ：另两个 3 在下标 2 和 5 ，|6 - 2| + |6 - 5| = 5
```

**示例 2：**

```
输入：arr = [10,5,10,10]
输出：[5,0,3,4]
解释：
- 下标 0 ：另两个 10 在下标 2 和 3 ，|0 - 2| + |0 - 3| = 5
- 下标 1 ：只有这一个 5 在数组中，所以到相同元素的间隔之和是 0
- 下标 2 ：另两个 10 在下标 0 和 3 ，|2 - 0| + |2 - 3| = 3
- 下标 3 ：另两个 10 在下标 0 和 2 ，|3 - 0| + |3 - 2| = 4
```

**提示：**

- `n == arr.length`
- `1 <= n <= 105`
- `1 <= arr[i] <= 105`

**注意：**本题与 [2615. 等值距离和](https://leetcode.cn/problems/sum-of-distances/) 相同。

## English Statement

You are given a **0-indexed** array of `n` integers `arr`.

The **interval** between two elements in `arr` is defined as the **absolute difference** between their indices. More formally, the **interval** between `arr[i]` and `arr[j]` is `|i - j|`.

Return *an array* `intervals` *of length* `n` *where* `intervals[i]` *is **the sum of intervals** between* `arr[i]` *and each element in* `arr` *with the same value as* `arr[i]`*.*

**Note:** `|x|` is the absolute value of `x`.

**Example 1:**

```
Input: arr = [2,1,3,1,2,3,3]
Output: [4,2,7,2,4,4,5]
Explanation:
- Index 0: Another 2 is found at index 4. |0 - 4| = 4
- Index 1: Another 1 is found at index 3. |1 - 3| = 2
- Index 2: Two more 3s are found at indices 5 and 6. |2 - 5| + |2 - 6| = 7
- Index 3: Another 1 is found at index 1. |3 - 1| = 2
- Index 4: Another 2 is found at index 0. |4 - 0| = 4
- Index 5: Two more 3s are found at indices 2 and 6. |5 - 2| + |5 - 6| = 4
- Index 6: Two more 3s are found at indices 2 and 5. |6 - 2| + |6 - 5| = 5
```

**Example 2:**

```
Input: arr = [10,5,10,10]
Output: [5,0,3,4]
Explanation:
- Index 0: Two more 10s are found at indices 2 and 3. |0 - 2| + |0 - 3| = 5
- Index 1: There is only one 5 in the array, so its sum of intervals to identical elements is 0.
- Index 2: Two more 10s are found at indices 0 and 3. |2 - 0| + |2 - 3| = 3
- Index 3: Two more 10s are found at indices 0 and 2. |3 - 0| + |3 - 2| = 4
```

**Constraints:**

- `n == arr.length`
- `1 <= n <= 105`
- `1 <= arr[i] <= 105`

**Note:** This question is the same as [2615: Sum of Distances.](https://leetcode.com/problems/sum-of-distances/description/)

## Hints

- For each unique value found in the array, store a sorted list of indices of elements that have this value in the array.
- One way of doing this is to use a HashMap that maps the values to their list of indices. Update this mapping as you iterate through the array.
- Process each list of indices separately and get the sum of intervals for the elements of that value by utilizing prefix sums.
- For each element, keep track of the sum of indices of the identical elements that have come before and that will come after respectively. Use this to calculate the sum of intervals for that element to the rest of the elements with identical values.

## Similar Questions

- [连续的子数组和](https://leetcode.cn/problems/continuous-subarray-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getDistances(self, arr: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> getDistances(vector<int>& arr) {
        
    }
};
```

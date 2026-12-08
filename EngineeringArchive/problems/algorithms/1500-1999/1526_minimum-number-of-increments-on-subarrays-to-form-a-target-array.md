---
id: "1526"
slug: "minimum-number-of-increments-on-subarrays-to-form-a-target-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","dynamic-programming","monotonic-stack"]
ac_rate: 73.80987636040571
likes: 132
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/"
---

# 1526. 形成目标数组的子数组最少增加次数 / Minimum Number of Increments on Subarrays to Form a Target Array

## 中文题目

给你一个整数数组 `target` 和一个数组 `initial` ，`initial` 数组与 `target` 数组有同样的大小，且一开始全部为 0 。

一次操作中，你可以从 `initial` 数组中选择 **任何** 子数组，并将每个值加 `1`。

返回从 `initial` 数组构造 `target` 数组的最少操作次数。

答案保证在 32 位整数以内。

**示例 1：**

```
输入：target = [1,2,3,2,1]
输出：3
解释：我们需要至少 3 次操作从 intial 数组得到 target 数组。
[0,0,0,0,0] 将下标为 0 到 4 的元素（包含二者）加 1 。
[1,1,1,1,1] 将下标为 1 到 3 的元素（包含二者）加 1 。
[1,2,2,2,1] 将下标为 2 的元素增加 1 。
[1,2,3,2,1] 得到了目标数组。
```

**示例 2：**

```
输入：target = [3,1,1,2]
输出：4
解释：(initial)[0,0,0,0] -> [1,1,1,1] -> [1,1,1,2] -> [2,1,1,2] -> [3,1,1,2] (target) 。
```

**示例 3：**

```
输入：target = [3,1,5,4,2]
输出：7
解释：(initial)[0,0,0,0,0] -> [1,1,1,1,1] -> [2,1,1,1,1] -> [3,1,1,1,1] 
                                  -> [3,1,2,2,2] -> [3,1,3,3,2] -> [3,1,4,4,2] -> [3,1,5,4,2] (target)。
```

**示例 4：**

```
输入：target = [1,1,1,1]
输出：1
```

**提示：**

- `1 <= target.length <= 105`
- `1 <= target[i] <= 105`
- 输入保证答案在 32 位整数范围内。

## English Statement

You are given an integer array `target`. You have an integer array `initial` of the same size as `target` with all elements initially zeros.

In one operation you can choose **any** subarray from `initial` and increment each value by one.

Return *the minimum number of operations to form a* `target` *array from* `initial`.

The test cases are generated so that the answer fits in a 32-bit integer.

**Example 1:**

```
Input: target = [1,2,3,2,1]
Output: 3
Explanation: We need at least 3 operations to form the target array from the initial array.
[0,0,0,0,0] increment 1 from index 0 to 4 (inclusive).
[1,1,1,1,1] increment 1 from index 1 to 3 (inclusive).
[1,2,2,2,1] increment 1 at index 2.
[1,2,3,2,1] target array is formed.
```

**Example 2:**

```
Input: target = [3,1,1,2]
Output: 4
Explanation: [0,0,0,0] -> [1,1,1,1] -> [1,1,1,2] -> [2,1,1,2] -> [3,1,1,2]
```

**Example 3:**

```
Input: target = [3,1,5,4,2]
Output: 7
Explanation: [0,0,0,0,0] -> [1,1,1,1,1] -> [2,1,1,1,1] -> [3,1,1,1,1] -> [3,1,2,2,2] -> [3,1,3,3,2] -> [3,1,4,4,2] -> [3,1,5,4,2].
```

**Constraints:**

- `1 <= target.length <= 105`
- `1 <= target[i] <= 105`
- ​​​​​​​The input is generated such that the answer fits inside a 32 bit integer.

## Hints

- For a given range of values in target, an optimal strategy is to increment the entire range by the minimum value. The minimum in a range could be obtained with Range minimum query or Segment trees algorithm.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minNumberOperations(self, target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minNumberOperations(vector<int>& target) {
        
    }
};
```

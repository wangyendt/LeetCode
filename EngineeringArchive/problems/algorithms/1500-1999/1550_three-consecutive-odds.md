---
id: "1550"
slug: "three-consecutive-odds"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 67.66728345669134
likes: 55
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/three-consecutive-odds/"
leetcode_com_url: "https://leetcode.com/problems/three-consecutive-odds/"
---

# 1550. 存在连续三个奇数的数组 / Three Consecutive Odds

## 中文题目

给你一个整数数组 `arr`，请你判断数组中是否存在连续三个元素都是奇数的情况：如果存在，请返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：arr = [2,6,4,1]
输出：false
解释：不存在连续三个元素都是奇数的情况。
```

**示例 2：**

```
输入：arr = [1,2,34,3,4,5,7,23,12]
输出：true
解释：存在连续三个元素都是奇数的情况，即 [5,7,23] 。
```

**提示：**

- `1 <= arr.length <= 1000`
- `1 <= arr[i] <= 1000`

## English Statement

Given an integer array `arr`, return `true` if there are three consecutive odd numbers in the array. Otherwise, return `false`.

**Example 1:**

```
Input: arr = [2,6,4,1]
Output: false
Explanation: There are no three consecutive odds.
```

**Example 2:**

```
Input: arr = [1,2,34,3,4,5,7,23,12]
Output: true
Explanation: [5,7,23] are three consecutive odds.
```

**Constraints:**

- `1 <= arr.length <= 1000`
- `1 <= arr[i] <= 1000`

## Hints

- Check every three consecutive numbers in the array for parity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def threeConsecutiveOdds(self, arr: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool threeConsecutiveOdds(vector<int>& arr) {
        
    }
};
```

---
id: "1053"
slug: "previous-permutation-with-one-swap"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 48.53150573471655
likes: 157
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/previous-permutation-with-one-swap/"
leetcode_com_url: "https://leetcode.com/problems/previous-permutation-with-one-swap/"
---

# 1053. 交换一次的先前排列 / Previous Permutation With One Swap

## 中文题目

给你一个正整数数组 `arr`（可能存在重复的元素），请你返回可在 **一次交换**（交换两数字 `arr[i]` 和 `arr[j]` 的位置）后得到的、按字典序排列小于 `arr` 的最大排列。

如果无法这么操作，就请返回原数组。

**示例 1：**

```
输入：arr = [3,2,1]
输出：[3,1,2]
解释：交换 2 和 1
```

**示例 2：**

```
输入：arr = [1,1,5]
输出：[1,1,5]
解释：已经是最小排列
```

**示例 3：**

```
输入：arr = [1,9,4,6,7]
输出：[1,7,4,6,9]
解释：交换 9 和 7
```

**提示：**

- `1 <= arr.length <= 104`
- `1 <= arr[i] <= 104`

## English Statement

Given an array of positive integers `arr` (not necessarily distinct), return *the* *lexicographically* *largest permutation that is smaller than* `arr`, that can be **made with exactly one swap**. If it cannot be done, then return the same array.

**Note** that a *swap* exchanges the positions of two numbers `arr[i]` and `arr[j]`

**Example 1:**

```
Input: arr = [3,2,1]
Output: [3,1,2]
Explanation: Swapping 2 and 1.
```

**Example 2:**

```
Input: arr = [1,1,5]
Output: [1,1,5]
Explanation: This is already the smallest permutation.
```

**Example 3:**

```
Input: arr = [1,9,4,6,7]
Output: [1,7,4,6,9]
Explanation: Swapping 9 and 7.
```

**Constraints:**

- `1 <= arr.length <= 104`
- `1 <= arr[i] <= 104`

## Hints

- You need to swap two values, one larger than the other. Where is the larger one located?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def prevPermOpt1(self, arr: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> prevPermOpt1(vector<int>& arr) {
        
    }
};
```

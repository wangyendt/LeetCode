---
id: "954"
slug: "array-of-doubled-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting"]
ac_rate: 39.74094889335334
likes: 208
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/array-of-doubled-pairs/"
leetcode_com_url: "https://leetcode.com/problems/array-of-doubled-pairs/"
---

# 954. 二倍数对数组 / Array of Doubled Pairs

## 中文题目

给定一个长度为偶数的整数数组 `arr`，只有对 `arr` 进行重组后可以满足 “对于每个 `0 <= i < len(arr) / 2`，都有 `arr[2 * i + 1] = 2 * arr[2 * i]`” 时，返回 `true`；否则，返回 `false`。

**示例 1：**

```
输入：arr = [3,1,3,6]
输出：false
```

**示例 2：**

```
输入：arr = [2,1,2,6]
输出：false
```

**示例 3：**

```
输入：arr = [4,-2,2,-4]
输出：true
解释：可以用 [-2,-4] 和 [2,4] 这两组组成 [-2,-4,2,4] 或是 [2,4,-2,-4]
```

**提示：**

- `0 <= arr.length <= 3 * 104`
- `arr.length` 是偶数
- `-105 <= arr[i] <= 105`

## English Statement

Given an integer array of even length `arr`, return `true` *if it is possible to reorder* `arr` *such that* `arr[2 * i + 1] = 2 * arr[2 * i]` *for every* `0 <= i < len(arr) / 2`*, or* `false` *otherwise*.

**Example 1:**

```
Input: arr = [3,1,3,6]
Output: false
```

**Example 2:**

```
Input: arr = [2,1,2,6]
Output: false
```

**Example 3:**

```
Input: arr = [4,-2,2,-4]
Output: true
Explanation: We can take two groups, [-2,-4] and [2,4] to form [-2,-4,2,4] or [2,4,-2,-4].
```

**Constraints:**

- `2 <= arr.length <= 3 * 104`
- `arr.length` is even.
- `-105 <= arr[i] <= 105`

## Hints

_No hints available._

## Similar Questions

- [从双倍数组中还原原数组](https://leetcode.cn/problems/find-original-array-from-doubled-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def canReorderDoubled(self, arr: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canReorderDoubled(vector<int>& arr) {
        
    }
};
```

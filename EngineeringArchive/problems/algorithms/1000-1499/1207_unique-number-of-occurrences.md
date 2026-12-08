---
id: "1207"
slug: "unique-number-of-occurrences"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 74.6197670421567
likes: 255
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/unique-number-of-occurrences/"
leetcode_com_url: "https://leetcode.com/problems/unique-number-of-occurrences/"
---

# 1207. 独一无二的出现次数 / Unique Number of Occurrences

## 中文题目

给你一个整数数组 `arr`，如果每个数的出现次数都是独一无二的，就返回 `true`；否则返回 `false`。

**示例 1：**

```
输入：arr = [1,2,2,1,1,3]
输出：true
解释：在该数组中，1 出现了 3 次，2 出现了 2 次，3 只出现了 1 次。没有两个数的出现次数相同。
```

**示例 2：**

```
输入：arr = [1,2]
输出：false
```

**示例 3：**

```
输入：arr = [-3,0,1,-3,1,1,1,-3,10,0]
输出：true
```

**提示：**

- `1 <= arr.length <= 1000`
- `-1000 <= arr[i] <= 1000`

## English Statement

Given an array of integers `arr`, return `true` *if the number of occurrences of each value in the array is **unique** or* `false` *otherwise*.

**Example 1:**

```
Input: arr = [1,2,2,1,1,3]
Output: true
Explanation: The value 1 has 3 occurrences, 2 has 2 and 3 has 1. No two values have the same number of occurrences.
```

**Example 2:**

```
Input: arr = [1,2]
Output: false
```

**Example 3:**

```
Input: arr = [-3,0,1,-3,1,1,1,-3,10,0]
Output: true
```

**Constraints:**

- `1 <= arr.length <= 1000`
- `-1000 <= arr[i] <= 1000`

## Hints

- Find the number of occurrences of each element in the array using a hash map.
- Iterate through the hash map and check if there is a repeated value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool uniqueOccurrences(vector<int>& arr) {
        
    }
};
```

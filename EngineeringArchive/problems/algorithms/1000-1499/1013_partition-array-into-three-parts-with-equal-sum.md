---
id: "1013"
slug: "partition-array-into-three-parts-with-equal-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 38.684435683883336
likes: 222
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-into-three-parts-with-equal-sum/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-into-three-parts-with-equal-sum/"
---

# 1013. 将数组分成和相等的三个部分 / Partition Array Into Three Parts With Equal Sum

## 中文题目

给你一个整数数组 `arr`，只有可以将其划分为三个和相等的 **非空** 部分时才返回 `true`，否则返回 `false`。

形式上，如果可以找出索引 `i + 1 < j` 且满足 `(arr[0] + arr[1] + ... + arr[i] == arr[i + 1] + arr[i + 2] + ... + arr[j - 1] == arr[j] + arr[j + 1] + ... + arr[arr.length - 1])` 就可以将数组三等分。

**示例 1：**

```
输入：arr = [0,2,1,-6,6,-7,9,1,2,0,1]
输出：true
解释：0 + 2 + 1 = -6 + 6 - 7 + 9 + 1 = 2 + 0 + 1
```

**示例 2：**

```
输入：arr = [0,2,1,-6,6,7,9,-1,2,0,1]
输出：false
```

**示例 3：**

```
输入：arr = [3,3,6,5,-2,2,5,1,-9,4]
输出：true
解释：3 + 3 = 6 = 5 - 2 + 2 + 5 + 1 - 9 + 4
```

**提示：**

- `3 <= arr.length <= 5 * 104`
- `-104 <= arr[i] <= 104`

## English Statement

Given an array of integers `arr`, return `true` if we can partition the array into three **non-empty** parts with equal sums.

Formally, we can partition the array if we can find indexes `i + 1 < j` with `(arr[0] + arr[1] + ... + arr[i] == arr[i + 1] + arr[i + 2] + ... + arr[j - 1] == arr[j] + arr[j + 1] + ... + arr[arr.length - 1])`

**Example 1:**

```
Input: arr = [0,2,1,-6,6,-7,9,1,2,0,1]
Output: true
Explanation: 0 + 2 + 1 = -6 + 6 - 7 + 9 + 1 = 2 + 0 + 1
```

**Example 2:**

```
Input: arr = [0,2,1,-6,6,7,9,-1,2,0,1]
Output: false
```

**Example 3:**

```
Input: arr = [3,3,6,5,-2,2,5,1,-9,4]
Output: true
Explanation: 3 + 3 = 6 = 5 - 2 + 2 + 5 + 1 - 9 + 4
```

**Constraints:**

- `3 <= arr.length <= 5 * 104`
- `-104 <= arr[i] <= 104`

## Hints

- If we have three parts with the same sum, what is the sum of each? If you can find the first part, can you find the second part?

## Similar Questions

- [找到数组的中间位置](https://leetcode.cn/problems/find-the-middle-index-in-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canThreePartsEqualSum(self, arr: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canThreePartsEqualSum(vector<int>& arr) {
        
    }
};
```

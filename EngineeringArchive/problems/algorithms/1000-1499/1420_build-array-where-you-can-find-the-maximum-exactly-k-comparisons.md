---
id: "1420"
slug: "build-array-where-you-can-find-the-maximum-exactly-k-comparisons"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming","prefix-sum"]
ac_rate: 63.90942156517658
likes: 101
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/"
leetcode_com_url: "https://leetcode.com/problems/build-array-where-you-can-find-the-maximum-exactly-k-comparisons/"
---

# 1420. 生成数组 / Build Array Where You Can Find The Maximum Exactly K Comparisons

## 中文题目

给定三个整数 `n`、`m` 和 `k` 。考虑使用下图描述的算法找出正整数数组中最大的元素。

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/04/19/e.png)

请你构建一个具有以下属性的数组 `arr` ：

- `arr` 中包含确切的 `n` 个整数。
- `1 <= arr[i] <= m` 其中 `(0 <= i < n)` 。
- 将上面提到的算法应用于 `arr` 之后，`search_cost` 的值等于 `k` 。

返回在满足上述条件的情况下构建数组 `arr` 的 *方法数量* ，由于答案可能会很大，所以 **必须** 对 `10^9 + 7` 取余。

**示例 1：**

```
输入：n = 2, m = 3, k = 1
输出：6
解释：可能的数组分别为 [1, 1], [2, 1], [2, 2], [3, 1], [3, 2] [3, 3]
```

**示例 2：**

```
输入：n = 5, m = 2, k = 3
输出：0
解释：没有数组可以满足上述条件
```

**示例 3：**

```
输入：n = 9, m = 1, k = 1
输出：1
解释：唯一可能的数组是 [1, 1, 1, 1, 1, 1, 1, 1, 1]
```

**提示：**

- `1 <= n <= 50`
- `1 <= m <= 100`
- `0 <= k <= n`

## English Statement

You are given three integers `n`, `m` and `k`. Consider the following algorithm to find the maximum element of an array of positive integers:

![](https://assets.leetcode.com/uploads/2020/04/02/e.png)

You should build the array arr which has the following properties:

- `arr` has exactly `n` integers.
- `1 <= arr[i] <= m` where `(0 <= i < n)`.
- After applying the mentioned algorithm to `arr`, the value `search_cost` is equal to `k`.

Return *the number of ways* to build the array `arr` under the mentioned conditions. As the answer may grow large, the answer **must be** computed modulo `109 + 7`.

**Example 1:**

```
Input: n = 2, m = 3, k = 1
Output: 6
Explanation: The possible arrays are [1, 1], [2, 1], [2, 2], [3, 1], [3, 2] [3, 3]
```

**Example 2:**

```
Input: n = 5, m = 2, k = 3
Output: 0
Explanation: There are no possible arrays that satisfy the mentioned conditions.
```

**Example 3:**

```
Input: n = 9, m = 1, k = 1
Output: 1
Explanation: The only possible array is [1, 1, 1, 1, 1, 1, 1, 1, 1]
```

**Constraints:**

- `1 <= n <= 50`
- `1 <= m <= 100`
- `0 <= k <= n`

## Hints

- Use dynamic programming approach. Build dp table where dp\[a\]\[b\]\[c\] is the number of ways you can start building the array starting from index a where the search\_cost = c and the maximum used integer was b.
- Recursively, solve the small sub-problems first. Optimize your answer by stopping the search if you exceeded k changes.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numOfArrays(self, n: int, m: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numOfArrays(int n, int m, int k) {
        
    }
};
```

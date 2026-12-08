---
id: "1497"
slug: "check-if-array-pairs-are-divisible-by-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 42.172332691896514
likes: 104
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/check-if-array-pairs-are-divisible-by-k/"
---

# 1497. 检查数组对是否可以被 k 整除 / Check If Array Pairs Are Divisible by k

## 中文题目

给你一个整数数组 `arr` 和一个整数 `k` ，其中数组长度是偶数，值为 `n` 。

现在需要把数组恰好分成 `n / 2` 对，以使每对数字的和都能够被 `k` 整除。

如果存在这样的分法，请返回 `true` ；否则，返回 `false`。

**示例 1：**

```
输入：arr = [1,2,3,4,5,10,6,7,8,9], k = 5
输出：true
解释：划分后的数字对为 (1,9),(2,8),(3,7),(4,6) 以及 (5,10) 。
```

**示例 2：**

```
输入：arr = [1,2,3,4,5,6], k = 7
输出：true
解释：划分后的数字对为 (1,6),(2,5) 以及 (3,4) 。
```

**示例 3：**

```
输入：arr = [1,2,3,4,5,6], k = 10
输出：false
解释：无法在将数组中的数字分为三对的同时满足每对数字和能够被 10 整除的条件。
```

**提示：**

- `arr.length == n`
- `1 <= n <= 105`
- `n` 为偶数
- `-109 <= arr[i] <= 109`
- `1 <= k <= 105`

## English Statement

Given an array of integers `arr` of even length `n` and an integer `k`.

We want to divide the array into exactly `n / 2` pairs such that the sum of each pair is divisible by `k`.

Return `true` *If you can find a way to do that or* `false` *otherwise*.

**Example 1:**

```
Input: arr = [1,2,3,4,5,10,6,7,8,9], k = 5
Output: true
Explanation: Pairs are (1,9),(2,8),(3,7),(4,6) and (5,10).
```

**Example 2:**

```
Input: arr = [1,2,3,4,5,6], k = 7
Output: true
Explanation: Pairs are (1,6),(2,5) and(3,4).
```

**Example 3:**

```
Input: arr = [1,2,3,4,5,6], k = 10
Output: false
Explanation: You can try all possible pairs to see that there is no way to divide arr into 3 pairs each with sum divisible by 10.
```

**Constraints:**

- `arr.length == n`
- `1 <= n <= 105`
- `n` is even.
- `-109 <= arr[i] <= 109`
- `1 <= k <= 105`

## Hints

- Keep an array of the frequencies of ((x % k) + k) % k for each x in arr.
- for each i in \[0, k - 1\] we need to check if freq\[i\] == freq\[k - i\]
- Take care of the case when i == k - i and when i == 0

## Similar Questions

- [统计可以被 K 整除的下标对数目](https://leetcode.cn/problems/count-array-pairs-divisible-by-k/) (Hard)
- [使数组可以被整除的最少删除次数](https://leetcode.cn/problems/minimum-deletions-to-make-array-divisible/) (Hard)
- [构成整天的下标对数目 II](https://leetcode.cn/problems/count-pairs-that-form-a-complete-day-ii/) (Medium)
- [构成整天的下标对数目 I](https://leetcode.cn/problems/count-pairs-that-form-a-complete-day-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canArrange(self, arr: list[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canArrange(vector<int>& arr, int k) {
        
    }
};
```

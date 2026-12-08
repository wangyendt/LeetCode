---
id: "2183"
slug: "count-array-pairs-divisible-by-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","counting","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 31.955153771160152
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-array-pairs-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/count-array-pairs-divisible-by-k/"
---

# 2183. 统计可以被 K 整除的下标对数目 / Count Array Pairs Divisible by K

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的整数数组 `nums` 和一个整数 `k` ，返回满足下述条件的下标对 `(i, j)` 的数目：

- `0 <= i < j <= n - 1` 且
- `nums[i] * nums[j]` 能被 `k` 整除。

**示例 1：**

```
输入：nums = [1,2,3,4,5], k = 2
输出：7
解释：
共有 7 对下标的对应积可以被 2 整除：
(0, 1)、(0, 3)、(1, 2)、(1, 3)、(1, 4)、(2, 3) 和 (3, 4)
它们的积分别是 2、4、6、8、10、12 和 20 。
其他下标对，例如 (0, 2) 和 (2, 4) 的乘积分别是 3 和 15 ，都无法被 2 整除。    
```

**示例 2：**

```
输入：nums = [1,2,3,4], k = 5
输出：0
解释：不存在对应积可以被 5 整除的下标对。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 105`

## English Statement

Given a **0-indexed** integer array `nums` of length `n` and an integer `k`, return *the **number of pairs*** `(i, j)` *such that:*

- `0 <= i < j <= n - 1` *and*
- `nums[i] * nums[j]` *is divisible by* `k`.

**Example 1:**

```
Input: nums = [1,2,3,4,5], k = 2
Output: 7
Explanation: 
The 7 pairs of indices whose corresponding products are divisible by 2 are
(0, 1), (0, 3), (1, 2), (1, 3), (1, 4), (2, 3), and (3, 4).
Their products are 2, 4, 6, 8, 10, 12, and 20 respectively.
Other pairs such as (0, 2) and (2, 4) have products 3 and 15 respectively, which are not divisible by 2.    
```

**Example 2:**

```
Input: nums = [1,2,3,4], k = 5
Output: 0
Explanation: There does not exist any pair of indices whose corresponding product is divisible by 5.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 105`

## Hints

- For any element in the array, what is the smallest number it should be multiplied with such that the product is divisible by k?
- The smallest number which should be multiplied with nums\[i\] so that the product is divisible by k is k / gcd(k, nums\[i\]). Now think about how you can store and update the count of such numbers present in the array efficiently.

## Similar Questions

- [单因数三元组](https://leetcode.cn/problems/number-of-single-divisor-triplets/) (Medium)
- [检查数组对是否可以被 k 整除](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/) (Medium)
- [优质数对的总数 II](https://leetcode.cn/problems/find-the-number-of-good-pairs-ii/) (Medium)
- [优质数对的总数 I](https://leetcode.cn/problems/find-the-number-of-good-pairs-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countPairs(vector<int>& nums, int k) {
        
    }
};
```

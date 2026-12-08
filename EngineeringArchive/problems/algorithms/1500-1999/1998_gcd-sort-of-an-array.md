---
id: "1998"
slug: "gcd-sort-of-an-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["union-find","array","math","greatest-common-divisor","number-theory","sorting","prime-factorization","euclidean-algorithm"]
ac_rate: 49.609493863474995
likes: 58
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/gcd-sort-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/gcd-sort-of-an-array/"
---

# 1998. 数组的最大公因数排序 / GCD Sort of an Array

## 中文题目

给你一个整数数组 `nums` ，你可以在 `nums` 上执行下述操作 **任意次** ：

- 如果 `gcd(nums[i], nums[j]) > 1` ，交换 `nums[i]` 和 `nums[j]` 的位置。其中 `gcd(nums[i], nums[j])` 是 `nums[i]` 和 `nums[j]` 的最大公因数。

如果能使用上述交换方式将 `nums` 按 **非递减顺序** 排列，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：nums = [7,21,3]
输出：true
解释：可以执行下述操作完成对 [7,21,3] 的排序：
- 交换 7 和 21 因为 gcd(7,21) = 7 。nums = [21,7,3]
- 交换 21 和 3 因为 gcd(21,3) = 3 。nums = [3,7,21]
```

**示例 2：**

```
输入：nums = [5,2,6,2]
输出：false
解释：无法完成排序，因为 5 不能与其他元素交换。
```

**示例 3：**

```
输入：nums = [10,5,9,3,15]
输出：true
解释：
可以执行下述操作完成对 [10,5,9,3,15] 的排序：
- 交换 10 和 15 因为 gcd(10,15) = 5 。nums = [15,5,9,3,10]
- 交换 15 和 3 因为 gcd(15,3) = 3 。nums = [3,5,9,15,10]
- 交换 10 和 15 因为 gcd(10,15) = 5 。nums = [3,5,9,10,15]
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `2 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`, and you can perform the following operation **any** number of times on `nums`:

- Swap the positions of two elements `nums[i]` and `nums[j]` if `gcd(nums[i], nums[j]) > 1` where `gcd(nums[i], nums[j])` is the **greatest common divisor** of `nums[i]` and `nums[j]`.

Return `true` *if it is possible to sort* `nums` *in **non-decreasing** order using the above swap method, or* `false` *otherwise.*

**Example 1:**

```
Input: nums = [7,21,3]
Output: true
Explanation: We can sort [7,21,3] by performing the following operations:
- Swap 7 and 21 because gcd(7,21) = 7. nums = [21,7,3]
- Swap 21 and 3 because gcd(21,3) = 3. nums = [3,7,21]
```

**Example 2:**

```
Input: nums = [5,2,6,2]
Output: false
Explanation: It is impossible to sort the array because 5 cannot be swapped with any other element.
```

**Example 3:**

```
Input: nums = [10,5,9,3,15]
Output: true
We can sort [10,5,9,3,15] by performing the following operations:
- Swap 10 and 15 because gcd(10,15) = 5. nums = [15,5,9,3,10]
- Swap 15 and 3 because gcd(15,3) = 3. nums = [3,5,9,15,10]
- Swap 10 and 15 because gcd(10,15) = 5. nums = [3,5,9,10,15]
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `2 <= nums[i] <= 105`

## Hints

- Can we build a graph with all the prime numbers and the original array?
- We can use union-find to determine which indices are connected (i.e., which indices can be swapped).

## Similar Questions

- [矩阵转换后的排名](https://leetcode.cn/problems/rank-transform-of-a-matrix/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def gcdSort(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool gcdSort(vector<int>& nums) {
        
    }
};
```

---
id: "2195"
slug: "append-k-integers-with-minimal-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","sorting"]
ac_rate: 26.08142268733759
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/append-k-integers-with-minimal-sum/"
leetcode_com_url: "https://leetcode.com/problems/append-k-integers-with-minimal-sum/"
---

# 2195. 向数组中追加 K 个整数 / Append K Integers With Minimal Sum

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。请你向 `nums` 中追加 `k` 个 **未** 出现在 `nums` 中的、**互不相同** 的 **正** 整数，并使结果数组的元素和 **最小** 。

返回追加到 `nums` 中的 `k` 个整数之和。

**示例 1：**

```
输入：nums = [1,4,25,10,25], k = 2
输出：5
解释：在该解法中，向数组中追加的两个互不相同且未出现的正整数是 2 和 3 。
nums 最终元素和为 1 + 4 + 25 + 10 + 25 + 2 + 3 = 70 ，这是所有情况中的最小值。
所以追加到数组中的两个整数之和是 2 + 3 = 5 ，所以返回 5 。
```

**示例 2：**

```
输入：nums = [5,6], k = 6
输出：25
解释：在该解法中，向数组中追加的两个互不相同且未出现的正整数是 1 、2 、3 、4 、7 和 8 。
nums 最终元素和为 5 + 6 + 1 + 2 + 3 + 4 + 7 + 8 = 36 ，这是所有情况中的最小值。
所以追加到数组中的两个整数之和是 1 + 2 + 3 + 4 + 7 + 8 = 25 ，所以返回 25 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 109`

## English Statement

You are given an integer array `nums` and an integer `k`. Append `k` **unique positive** integers that do **not** appear in `nums` to `nums` such that the resulting total sum is **minimum**.

Return *the sum of the* `k` *integers appended to* `nums`.

**Example 1:**

```
Input: nums = [1,4,25,10,25], k = 2
Output: 5
Explanation: The two unique positive integers that do not appear in nums which we append are 2 and 3.
The resulting sum of nums is 1 + 4 + 25 + 10 + 25 + 2 + 3 = 70, which is the minimum.
The sum of the two integers appended is 2 + 3 = 5, so we return 5.
```

**Example 2:**

```
Input: nums = [5,6], k = 6
Output: 25
Explanation: The six unique positive integers that do not appear in nums which we append are 1, 2, 3, 4, 7, and 8.
The resulting sum of nums is 5 + 6 + 1 + 2 + 3 + 4 + 7 + 8 = 36, which is the minimum. 
The sum of the six integers appended is 1 + 2 + 3 + 4 + 7 + 8 = 25, so we return 25.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 108`

## Hints

- The k smallest numbers that do not appear in nums will result in the minimum sum.
- Recall that the sum of the first n positive numbers is equal to n \* (n+1) / 2.
- Initialize the answer as the sum of 1 to k. Then, adjust the answer depending on the values in nums.

## Similar Questions

- [移掉 K 位数字](https://leetcode.cn/problems/remove-k-digits/) (Medium)
- [找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/) (Easy)
- [第 k 个缺失的正整数](https://leetcode.cn/problems/kth-missing-positive-number/) (Easy)
- [从一个范围内选择最多整数 I](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-i/) (Medium)
- [从一个范围内选择最多整数 II](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimalKSum(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimalKSum(vector<int>& nums, int k) {
        
    }
};
```

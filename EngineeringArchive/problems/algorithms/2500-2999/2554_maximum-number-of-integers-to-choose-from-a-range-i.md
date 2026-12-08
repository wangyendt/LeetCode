---
id: "2554"
slug: "maximum-number-of-integers-to-choose-from-a-range-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","binary-search","sorting"]
ac_rate: 59.935379644588046
likes: 22
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-integers-to-choose-from-a-range-i/"
---

# 2554. 从一个范围内选择最多整数 I / Maximum Number of Integers to Choose From a Range I

## 中文题目

给你一个整数数组 `banned` 和两个整数 `n` 和 `maxSum` 。你需要按照以下规则选择一些整数：

- 被选择整数的范围是 `[1, n]` 。
- 每个整数 **至多** 选择 **一次** 。
- 被选择整数不能在数组 `banned` 中。
- 被选择整数的和不超过 `maxSum` 。

请你返回按照上述规则 **最多** 可以选择的整数数目。

**示例 1：**

```
输入：banned = [1,6,5], n = 5, maxSum = 6
输出：2
解释：你可以选择整数 2 和 4 。
2 和 4 在范围 [1, 5] 内，且它们都不在 banned 中，它们的和是 6 ，没有超过 maxSum 。
```

**示例 2：**

```
输入：banned = [1,2,3,4,5,6,7], n = 8, maxSum = 1
输出：0
解释：按照上述规则无法选择任何整数。
```

**示例 3：**

```
输入：banned = [11], n = 7, maxSum = 50
输出：7
解释：你可以选择整数 1, 2, 3, 4, 5, 6 和 7 。
它们都在范围 [1, 7] 中，且都没出现在 banned 中，它们的和是 28 ，没有超过 maxSum 。
```

**提示：**

- `1 <= banned.length <= 104`
- `1 <= banned[i], n <= 104`
- `1 <= maxSum <= 109`

## English Statement

You are given an integer array `banned` and two integers `n` and `maxSum`. You are choosing some number of integers following the below rules:

- The chosen integers have to be in the range `[1, n]`.
- Each integer can be chosen **at most once**.
- The chosen integers should not be in the array `banned`.
- The sum of the chosen integers should not exceed `maxSum`.

Return *the **maximum** number of integers you can choose following the mentioned rules*.

**Example 1:**

```
Input: banned = [1,6,5], n = 5, maxSum = 6
Output: 2
Explanation: You can choose the integers 2 and 4.
2 and 4 are from the range [1, 5], both did not appear in banned, and their sum is 6, which did not exceed maxSum.
```

**Example 2:**

```
Input: banned = [1,2,3,4,5,6,7], n = 8, maxSum = 1
Output: 0
Explanation: You cannot choose any integer while following the mentioned conditions.
```

**Example 3:**

```
Input: banned = [11], n = 7, maxSum = 50
Output: 7
Explanation: You can choose the integers 1, 2, 3, 4, 5, 6, and 7.
They are from the range [1, 7], all did not appear in banned, and their sum is 28, which did not exceed maxSum.
```

**Constraints:**

- `1 <= banned.length <= 104`
- `1 <= banned[i], n <= 104`
- `1 <= maxSum <= 109`

## Hints

- Keep the banned numbers that are less than or equal to n in a set.
- Loop over the numbers from 1 to n and if the number is not banned, use it.
- Keep adding numbers while they are not banned, and their sum is less than or equal to k.

## Similar Questions

- [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) (Hard)
- [找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/) (Easy)
- [向数组中追加 K 个整数](https://leetcode.cn/problems/append-k-integers-with-minimal-sum/) (Medium)
- [替换数组中的元素](https://leetcode.cn/problems/replace-elements-in-an-array/) (Medium)
- [从一个范围内选择最多整数 II](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxCount(vector<int>& banned, int n, int maxSum) {
        
    }
};
```

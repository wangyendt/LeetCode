---
id: "2180"
slug: "count-integers-with-even-digit-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 67.44565217391305
likes: 83
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-integers-with-even-digit-sum/"
leetcode_com_url: "https://leetcode.com/problems/count-integers-with-even-digit-sum/"
---

# 2180. 统计各位数字之和为偶数的整数个数 / Count Integers With Even Digit Sum

## 中文题目

给你一个正整数 `num` ，请你统计并返回 **小于或等于** `num` 且各位数字之和为 **偶数** 的正整数的数目。

正整数的 **各位数字之和** 是其所有位上的对应数字相加的结果。

**示例 1：**

```
输入：num = 4
输出：2
解释：
只有 2 和 4 满足小于等于 4 且各位数字之和为偶数。    
```

**示例 2：**

```
输入：num = 30
输出：14
解释：
只有 14 个整数满足小于等于 30 且各位数字之和为偶数，分别是： 
2、4、6、8、11、13、15、17、19、20、22、24、26 和 28 。
```

**提示：**

- `1 <= num <= 1000`

## English Statement

Given a positive integer `num`, return *the number of positive integers **less than or equal to*** `num` *whose digit sums are **even***.

The **digit sum** of a positive integer is the sum of all its digits.

**Example 1:**

```
Input: num = 4
Output: 2
Explanation:
The only integers less than or equal to 4 whose digit sums are even are 2 and 4.    
```

**Example 2:**

```
Input: num = 30
Output: 14
Explanation:
The 14 integers less than or equal to 30 whose digit sums are even are
2, 4, 6, 8, 11, 13, 15, 17, 19, 20, 22, 24, 26, and 28.
```

**Constraints:**

- `1 <= num <= 1000`

## Hints

- Iterate through all integers from 1 to num.
- For any integer, extract the individual digits to compute their sum and check if it is even.

## Similar Questions

- [个位数字为 K 的整数之和](https://leetcode.cn/problems/sum-of-numbers-with-units-digit-k/) (Medium)
- [字符串转化后的各位数字之和](https://leetcode.cn/problems/sum-of-digits-of-string-after-convert/) (Easy)
- [买钢笔和铅笔的方案数](https://leetcode.cn/problems/number-of-ways-to-buy-pens-and-pencils/) (Medium)
- [分割数组中数字的数位](https://leetcode.cn/problems/separate-the-digits-in-an-array/) (Easy)
- [判断是否可以赢得数字游戏](https://leetcode.cn/problems/find-if-digit-game-can-be-won/) (Easy)
- [统计偶好数](https://leetcode.cn/problems/count-evenly-good-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countEven(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countEven(int num) {
        
    }
};
```

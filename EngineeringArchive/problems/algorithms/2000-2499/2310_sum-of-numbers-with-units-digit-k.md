---
id: "2310"
slug: "sum-of-numbers-with-units-digit-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math","dynamic-programming","enumeration"]
ac_rate: 29.77264617423663
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-numbers-with-units-digit-k/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-numbers-with-units-digit-k/"
---

# 2310. 个位数字为 K 的整数之和 / Sum of Numbers With Units Digit K

## 中文题目

给你两个整数 `num` 和 `k` ，考虑具有以下属性的正整数多重集：

- 每个整数个位数字都是 `k` 。
- 所有整数之和是 `num` 。

返回该多重集的最小大小，如果不存在这样的多重集，返回 `-1` 。

注意：

- 多重集与集合类似，但多重集可以包含多个同一整数，空多重集的和为 `0` 。
- **个位数字** 是数字最右边的数位。

**示例 1：**

```
输入：num = 58, k = 9
输出：2
解释：
多重集 [9,49] 满足题目条件，和为 58 且每个整数的个位数字是 9 。
另一个满足条件的多重集是 [19,39] 。
可以证明 2 是满足题目条件的多重集的最小长度。
```

**示例 2：**

```
输入：num = 37, k = 2
输出：-1
解释：个位数字为 2 的整数无法相加得到 37 。
```

**示例 3：**

```
输入：num = 0, k = 7
输出：0
解释：空多重集的和为 0 。
```

**提示：**

- `0 <= num <= 3000`
- `0 <= k <= 9`

## English Statement

Given two integers `num` and `k`, consider a set of positive integers with the following properties:

- The units digit of each integer is `k`.
- The sum of the integers is `num`.

Return *the **minimum** possible size of such a set, or* `-1` *if no such set exists.*

Note:

- The set can contain multiple instances of the same integer, and the sum of an empty set is considered `0`.
- The **units digit** of a number is the rightmost digit of the number.

**Example 1:**

```
Input: num = 58, k = 9
Output: 2
Explanation:
One valid set is [9,49], as the sum is 58 and each integer has a units digit of 9.
Another valid set is [19,39].
It can be shown that 2 is the minimum possible size of a valid set.
```

**Example 2:**

```
Input: num = 37, k = 2
Output: -1
Explanation: It is not possible to obtain a sum of 37 using only integers that have a units digit of 2.
```

**Example 3:**

```
Input: num = 0, k = 7
Output: 0
Explanation: The sum of an empty set is considered 0.
```

**Constraints:**

- `0 <= num <= 3000`
- `0 <= k <= 9`

## Hints

- Try solving this recursively.
- Create a method that takes an integer x as a parameter. This method returns the minimum possible size of a set where each number has units digit k and the sum of the numbers in the set is x.

## Similar Questions

- [范围内的数字计数](https://leetcode.cn/problems/digit-count-in-range/) (Hard)
- [统计各位数字之和为偶数的整数个数](https://leetcode.cn/problems/count-integers-with-even-digit-sum/) (Easy)
- [反转之后的数字和](https://leetcode.cn/problems/sum-of-number-and-its-reverse/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumNumbers(self, num: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumNumbers(int num, int k) {
        
    }
};
```

---
id: "2520"
slug: "count-the-digits-that-divide-a-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 83.26742863333514
likes: 57
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-the-digits-that-divide-a-number/"
leetcode_com_url: "https://leetcode.com/problems/count-the-digits-that-divide-a-number/"
---

# 2520. 统计能整除数字的位数 / Count the Digits That Divide a Number

## 中文题目

给你一个整数 `num` ，返回 `num` 中能整除 `num` 的数位的数目。

如果满足 `nums % val == 0` ，则认为整数 `val` 可以整除 `nums` 。

**示例 1：**

```
输入：num = 7
输出：1
解释：7 被自己整除，因此答案是 1 。
```

**示例 2：**

```
输入：num = 121
输出：2
解释：121 可以被 1 整除，但无法被 2 整除。由于 1 出现两次，所以返回 2 。
```

**示例 3：**

```
输入：num = 1248
输出：4
解释：1248 可以被它每一位上的数字整除，因此答案是 4 。
```

**提示：**

- `1 <= num <= 109`
- `num` 的数位中不含 `0`

## English Statement

Given an integer `num`, return *the number of digits in `num` that divide* `num`.

An integer `val` divides `nums` if `nums % val == 0`.

**Example 1:**

```
Input: num = 7
Output: 1
Explanation: 7 divides itself, hence the answer is 1.
```

**Example 2:**

```
Input: num = 121
Output: 2
Explanation: 121 is divisible by 1, but not 2. Since 1 occurs twice as a digit, we return 2.
```

**Example 3:**

```
Input: num = 1248
Output: 4
Explanation: 1248 is divisible by all of its digits, hence the answer is 4.
```

**Constraints:**

- `1 <= num <= 109`
- `num` does not contain `0` as one of its digits.

## Hints

- Use mod by 10 to retrieve the least significant digit of the number
- Divide the number by 10, then round it down so that the second least significant digit becomes the least significant digit of the number
- Use your language’s mod operator to see if a number is a divisor of another.

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)
- [自除数](https://leetcode.cn/problems/self-dividing-numbers/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countDigits(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDigits(int num) {
        
    }
};
```

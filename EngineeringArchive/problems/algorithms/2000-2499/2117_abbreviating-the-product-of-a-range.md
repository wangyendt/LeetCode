---
id: "2117"
slug: "abbreviating-the-product-of-a-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","number-theory"]
ac_rate: 29.99372253609542
likes: 12
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/abbreviating-the-product-of-a-range/"
leetcode_com_url: "https://leetcode.com/problems/abbreviating-the-product-of-a-range/"
---

# 2117. 一个区间内所有数乘积的缩写 / Abbreviating the Product of a Range

## 中文题目

给你两个正整数 `left` 和 `right` ，满足 `left <= right` 。请你计算 **闭区间** `[left, right]` 中所有整数的 **乘积** 。

由于乘积可能非常大，你需要将它按照以下步骤 **缩写** ：

1. 统计乘积中 **后缀** 0 的数目，并 **移除** 这些 0 ，将这个数目记为 `C` 。

   - 比方说，`1000` 中有 `3` 个后缀 0 ，`546` 中没有后缀 0 。
2. 将乘积中剩余数字的位数记为 `d` 。如果 `d > 10` ，那么将乘积表示为 `<pre>...<suf>` 的形式，其中 `<pre>` 表示乘积最 **开始** 的 `5` 个数位，`<suf>` 表示删除后缀 0 **之后** 结尾的 `5` 个数位。如果 `d <= 10` ，我们不对它做修改。

   - 比方说，我们将 `1234567654321` 表示为 `12345...54321` ，但是 `1234567` 仍然表示为 `1234567` 。
3. 最后，将乘积表示为 **字符串** `"<pre>...<suf>eC"` 。

   - 比方说，`12345678987600000` 被表示为 `"12345...89876e5"` 。

请你返回一个字符串，表示 **闭区间** `[left, right]` 中所有整数 **乘积** 的 **缩写** 。

**示例 1：**

```
输入：left = 1, right = 4
输出："24e0"
解释：
乘积为 1 × 2 × 3 × 4 = 24 。
由于没有后缀 0 ，所以 24 保持不变，缩写的结尾为 "e0" 。
因为乘积的结果是 2 位数，小于 10 ，所欲我们不进一步将它缩写。
所以，最终将乘积表示为 "24e0" 。
```

**示例 2：**

```
输入：left = 2, right = 11
输出："399168e2"
解释：乘积为 39916800 。
有 2 个后缀 0 ，删除后得到 399168 。缩写的结尾为 "e2" 。 
删除后缀 0 后是 6 位数，不需要进一步缩写。 
所以，最终将乘积表示为 "399168e2" 。
```

**示例 3：**

```
输入：left = 371, right = 375
输出："7219856259e3"
解释：乘积为 7219856259000 。
```

**提示：**

- `1 <= left <= right <= 104`

## English Statement

You are given two positive integers `left` and `right` with `left <= right`. Calculate the **product** of all integers in the **inclusive** range `[left, right]`.

Since the product may be very large, you will **abbreviate** it following these steps:

1. Count all **trailing** zeros in the product and **remove** them. Let us denote this count as `C`.

   - For example, there are `3` trailing zeros in `1000`, and there are `0` trailing zeros in `546`.
2. Denote the remaining number of digits in the product as `d`. If `d > 10`, then express the product as `<pre>...<suf>` where `<pre>` denotes the **first** `5` digits of the product, and `<suf>` denotes the **last** `5` digits of the product **after** removing all trailing zeros. If `d <= 10`, we keep it unchanged.

   - For example, we express `1234567654321` as `12345...54321`, but `1234567` is represented as `1234567`.
3. Finally, represent the product as a **string** `"<pre>...<suf>eC"`.

   - For example, `12345678987600000` will be represented as `"12345...89876e5"`.

Return *a string denoting the **abbreviated product** of all integers in the **inclusive** range* `[left, right]`.

**Example 1:**

```
Input: left = 1, right = 4
Output: "24e0"
Explanation: The product is 1 × 2 × 3 × 4 = 24.
There are no trailing zeros, so 24 remains the same. The abbreviation will end with "e0".
Since the number of digits is 2, which is less than 10, we do not have to abbreviate it further.
Thus, the final representation is "24e0".
```

**Example 2:**

```
Input: left = 2, right = 11
Output: "399168e2"
Explanation: The product is 39916800.
There are 2 trailing zeros, which we remove to get 399168. The abbreviation will end with "e2".
The number of digits after removing the trailing zeros is 6, so we do not abbreviate it further.
Hence, the abbreviated product is "399168e2".
```

**Example 3:**

```
Input: left = 371, right = 375
Output: "7219856259e3"
Explanation: The product is 7219856259000.
```

**Constraints:**

- `1 <= left <= right <= 104`

## Hints

- Calculating the number of trailing zeros, the last five digits, and the first five digits can all be done separately.
- Use a prime factorization property to find the number of trailing zeros. Use modulo to find the last 5 digits. Use a logarithm property to find the first 5 digits.
- The number of trailing zeros C is nothing but the number of times the product is completely divisible by 10. Since 2 and 5 are the only prime factors of 10, C will be equal to the minimum number of times 2 or 5 appear in the prime factorization of the product.
- Iterate through the integers from left to right. For every integer, keep dividing it by 2 as long as it is divisible by 2 and C occurrences of 2 haven't been removed in total. Repeat this process for 5. Finally, multiply the integer under modulo of 10^5 with the product obtained till now to obtain the last five digits.
- The product P can be represented as P=10^(x+y) where x is the integral part and y is the fractional part of x+y. Using the property "if S = A \* B, then log(S) = log(A) + log(B)", we can write x+y = log\_10(P) = sum(log\_10(i)) for each integer i in \[left, right\]. Once we obtain the sum, the first five digits can be represented as floor(10^(y+4)).

## Similar Questions

- [阶乘后的零](https://leetcode.cn/problems/factorial-trailing-zeroes/) (Medium)
- [转角路径的乘积中最多能有几个尾随零](https://leetcode.cn/problems/maximum-trailing-zeros-in-a-cornered-path/) (Medium)
- [找到所有好下标](https://leetcode.cn/problems/find-all-good-indices/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def abbreviateProduct(self, left: int, right: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string abbreviateProduct(int left, int right) {
        
    }
};
```

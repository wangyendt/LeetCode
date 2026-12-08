---
id: "1945"
slug: "sum-of-digits-of-string-after-convert"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 70.40623388529193
likes: 64
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-digits-of-string-after-convert/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-digits-of-string-after-convert/"
---

# 1945. 字符串转化后的各位数字之和 / Sum of Digits of String After Convert

## 中文题目

给你一个由小写字母组成的字符串 `s` ，以及一个整数 `k` 。你的任务是通过一种特殊处理将字符串转为整数，然后通过重复对它的数位求和 `k` 次来进行转换。更具体地说，执行以下步骤：

1. 用字母在字母表中的位置 **替换** 该字母，将 `s` **转化** 为一个整数（也就是，`'a'` 用 `1` 替换，`'b'` 用 `2` 替换，... `'z'` 用 `26` 替换）。
2. 接着，将整数 **转换** 为其 **各位数字之和** 。
3. 共重复 **转换** 操作（第 2 步） `k` **次** 。

例如，如果 `s = "zbax"` 且 `k = 2` ，那么执行下述步骤后得到的结果是整数 `8` ：

- **转化：**`"zbax" ➝ "(26)(2)(1)(24)" ➝ "262124" ➝ 262124`
- **转换 #1**：`262124 ➝ 2 + 6 + 2 + 1 + 2 + 4 ➝ 17`
- **转换 #2**：`17 ➝ 1 + 7 ➝ 8`

返回执行上述 **操作** 后得到的 **结果整数**。

**示例 1：**

**输入：**s = "iiii", k = 1

**输出：**36

**解释：**

操作如下：

- 转化："iiii" ➝ "(9)(9)(9)(9)" ➝ "9999" ➝ 9999
- 转换 #1：9999 ➝ 9 + 9 + 9 + 9 ➝ 36

因此，结果整数为 36 。

**示例 2：**

**输入：**s = "leetcode", k = 2

**输出：**6

**解释：**

操作如下：

- 转化："leetcode" ➝ "(12)(5)(5)(20)(3)(15)(4)(5)" ➝ "12552031545" ➝ 12552031545
- 转换 #1：12552031545 ➝ 1 + 2 + 5 + 5 + 2 + 0 + 3 + 1 + 5 + 4 + 5 ➝ 33
- 转换 #2：33 ➝ 3 + 3 ➝ 6

因此，结果整数为 6 。

**示例 3：**

**输入：**s = "zbax", k = 2

**输出：**8

**提示：**

- `1 <= s.length <= 100`
- `1 <= k <= 10`
- `s` 由小写英文字母组成

## English Statement

You are given a string `s` consisting of lowercase English letters, and an integer `k`. Your task is to *convert* the string into an integer by a special process, and then *transform* it by summing its digits repeatedly `k` times. More specifically, perform the following steps:

1. **Convert** `s` into an integer by replacing each letter with its position in the alphabet (i.e. replace `'a'` with `1`, `'b'` with `2`, ..., `'z'` with `26`).
2. **T****ransform** the integer by replacing it with the **sum of its digits**.
3. Repeat the **transform** operation (step 2) `k` **times** in total.

For example, if `s = "zbax"` and `k = 2`, then the resulting integer would be `8` by the following operations:

1. **Convert**: `"zbax" ➝ "(26)(2)(1)(24)" ➝ "262124" ➝ 262124`
2. **Transform #1**: `262124 ➝ 2 + 6 + 2 + 1 + 2 + 4 ➝ 17`
3. **Transform #2**: `17 ➝ 1 + 7 ➝ 8`

Return the **resulting** **integer** after performing the **operations** described above.

**Example 1:**

**Input:** s = "iiii", k = 1

**Output:** 36

**Explanation:**

The operations are as follows:  
 - Convert: "iiii" ➝ "(9)(9)(9)(9)" ➝ "9999" ➝ 9999  
 - Transform #1: 9999 ➝ 9 + 9 + 9 + 9 ➝ 36  
 Thus the resulting integer is 36.

**Example 2:**

**Input:** s = "leetcode", k = 2

**Output:** 6

**Explanation:**

The operations are as follows:  
 - Convert: "leetcode" ➝ "(12)(5)(5)(20)(3)(15)(4)(5)" ➝ "12552031545" ➝ 12552031545  
 - Transform #1: 12552031545 ➝ 1 + 2 + 5 + 5 + 2 + 0 + 3 + 1 + 5 + 4 + 5 ➝ 33  
 - Transform #2: 33 ➝ 3 + 3 ➝ 6  
 Thus the resulting integer is 6.

**Example 3:**

**Input:** s = "zbax", k = 2

**Output:** 8

**Constraints:**

- `1 <= s.length <= 100`
- `1 <= k <= 10`
- `s` consists of lowercase English letters.

## Hints

- First, let's note that after the first transform the value will be at most 100 \* 10 which is not much
- After The first transform, we can just do the rest of the transforms by brute force

## Similar Questions

- [快乐数](https://leetcode.cn/problems/happy-number/) (Easy)
- [各位相加](https://leetcode.cn/problems/add-digits/) (Easy)
- [统计各位数字之和为偶数的整数个数](https://leetcode.cn/problems/count-integers-with-even-digit-sum/) (Easy)
- [替换为数位和以后的最小元素](https://leetcode.cn/problems/minimum-element-after-replacement-with-digit-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def getLucky(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getLucky(string s, int k) {
        
    }
};
```

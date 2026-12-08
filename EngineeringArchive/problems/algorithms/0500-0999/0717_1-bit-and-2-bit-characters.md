---
id: "717"
slug: "1-bit-and-2-bit-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 56.39921793408302
likes: 346
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/1-bit-and-2-bit-characters/"
leetcode_com_url: "https://leetcode.com/problems/1-bit-and-2-bit-characters/"
---

# 717. 1 比特与 2 比特字符 / 1-bit and 2-bit Characters

## 中文题目

有两种特殊字符：

- 第一种字符可以用一比特 `0` 表示
- 第二种字符可以用两比特（`10` 或 `11`）表示

给你一个以 `0` 结尾的二进制数组 `bits` ，如果最后一个字符必须是一个一比特字符，则返回 `true` 。

**示例 1:**

```
输入: bits = [1, 0, 0]
输出: true
解释: 唯一的解码方式是将其解析为一个两比特字符和一个一比特字符。
所以最后一个字符是一比特字符。
```

**示例 2:**

```
输入：bits = [1,1,1,0]
输出：false
解释：唯一的解码方式是将其解析为两比特字符和两比特字符。
所以最后一个字符不是一比特字符。
```

**提示:**

- `1 <= bits.length <= 1000`
- `bits[i]` 为 `0` 或 `1`

## English Statement

We have two special characters:

- The first character can be represented by one bit `0`.
- The second character can be represented by two bits (`10` or `11`).

Given a binary array `bits` that ends with `0`, return `true` if the last character must be a one-bit character.

**Example 1:**

```
Input: bits = [1,0,0]
Output: true
Explanation: The only way to decode it is two-bit character and one-bit character.
So the last character is one-bit character.
```

**Example 2:**

```
Input: bits = [1,1,1,0]
Output: false
Explanation: The only way to decode it is two-bit character and two-bit character.
So the last character is not one-bit character.
```

**Constraints:**

- `1 <= bits.length <= 1000`
- `bits[i]` is either `0` or `1`.

## Hints

- Keep track of where the next character starts. At the end, you want to know if you started on the last bit.

## Similar Questions

- [格雷编码](https://leetcode.cn/problems/gray-code/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isOneBitCharacter(self, bits: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isOneBitCharacter(vector<int>& bits) {
        
    }
};
```

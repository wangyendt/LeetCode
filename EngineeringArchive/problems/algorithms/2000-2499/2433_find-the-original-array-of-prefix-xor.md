---
id: "2433"
slug: "find-the-original-array-of-prefix-xor"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 86.42606746738693
likes: 33
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-original-array-of-prefix-xor/"
leetcode_com_url: "https://leetcode.com/problems/find-the-original-array-of-prefix-xor/"
---

# 2433. 找出前缀异或的原始数组 / Find The Original Array of Prefix Xor

## 中文题目

给你一个长度为 `n` 的 **整数** 数组 `pref` 。找出并返回满足下述条件且长度为 `n` 的数组 `arr` ：

- `pref[i] = arr[0] ^ arr[1] ^ ... ^ arr[i]`.

注意 `^` 表示 **按位异或**（bitwise-xor）运算。

可以证明答案是 **唯一** 的。

**示例 1：**

```
输入：pref = [5,2,0,3,1]
输出：[5,7,2,3,2]
解释：从数组 [5,7,2,3,2] 可以得到如下结果：
- pref[0] = 5
- pref[1] = 5 ^ 7 = 2
- pref[2] = 5 ^ 7 ^ 2 = 0
- pref[3] = 5 ^ 7 ^ 2 ^ 3 = 3
- pref[4] = 5 ^ 7 ^ 2 ^ 3 ^ 2 = 1
```

**示例 2：**

```
输入：pref = [13]
输出：[13]
解释：pref[0] = arr[0] = 13
```

**提示：**

- `1 <= pref.length <= 105`
- `0 <= pref[i] <= 106`

## English Statement

You are given an **integer** array `pref` of size `n`. Find and return *the array* `arr` *of size* `n` *that satisfies*:

- `pref[i] = arr[0] ^ arr[1] ^ ... ^ arr[i]`.

Note that `^` denotes the **bitwise-xor** operation.

It can be proven that the answer is **unique**.

**Example 1:**

```
Input: pref = [5,2,0,3,1]
Output: [5,7,2,3,2]
Explanation: From the array [5,7,2,3,2] we have the following:
- pref[0] = 5.
- pref[1] = 5 ^ 7 = 2.
- pref[2] = 5 ^ 7 ^ 2 = 0.
- pref[3] = 5 ^ 7 ^ 2 ^ 3 = 3.
- pref[4] = 5 ^ 7 ^ 2 ^ 3 ^ 2 = 1.
```

**Example 2:**

```
Input: pref = [13]
Output: [13]
Explanation: We have pref[0] = arr[0] = 13.
```

**Constraints:**

- `1 <= pref.length <= 105`
- `0 <= pref[i] <= 106`

## Hints

- Consider the following equation: x ^ a = b. How can you find x?
- Notice that arr\[i\] ^ pref\[i-1\] = pref\[i\]. This is the same as the previous equation.

## Similar Questions

- [只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii/) (Medium)
- [形成两个异或相等数组的三元组数目](https://leetcode.cn/problems/count-triplets-that-can-form-two-arrays-of-equal-xor/) (Medium)
- [解码异或后的数组](https://leetcode.cn/problems/decode-xored-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findArray(self, pref: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findArray(vector<int>& pref) {
        
    }
};
```

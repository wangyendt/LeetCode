---
id: "1108"
slug: "defanging-an-ip-address"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 85.05771382893685
likes: 155
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/defanging-an-ip-address/"
leetcode_com_url: "https://leetcode.com/problems/defanging-an-ip-address/"
---

# 1108. IP 地址无效化 / Defanging an IP Address

## 中文题目

给你一个有效的 [IPv4](https://baike.baidu.com/item/IPv4) 地址 `address`，返回这个 IP 地址的无效化版本。

所谓无效化 IP 地址，其实就是用 `"[.]"` 代替了每个 `"."`。

**示例 1：**

```
输入：address = "1.1.1.1"
输出："1[.]1[.]1[.]1"
```

**示例 2：**

```
输入：address = "255.100.50.0"
输出："255[.]100[.]50[.]0"
```

**提示：**

- 给出的 `address` 是一个有效的 IPv4 地址

## English Statement

Given a valid (IPv4) IP `address`, return a defanged version of that IP address.

A *defanged IP address* replaces every period `"."` with `"[.]"`.

**Example 1:**

```
Input: address = "1.1.1.1"
Output: "1[.]1[.]1[.]1"
```

**Example 2:**

```
Input: address = "255.100.50.0"
Output: "255[.]100[.]50[.]0"
```

**Constraints:**

- The given `address` is a valid IPv4 address.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def defangIPaddr(self, address: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string defangIPaddr(string address) {
        
    }
};
```

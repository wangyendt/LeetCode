---
id: "777"
slug: "swap-adjacent-in-lr-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 39.90467729542835
likes: 309
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/swap-adjacent-in-lr-string/"
leetcode_com_url: "https://leetcode.com/problems/swap-adjacent-in-lr-string/"
---

# 777. 在 LR 字符串中交换相邻字符 / Swap Adjacent in LR String

## 中文题目

在一个由 `'L'` , `'R'` 和 `'X'` 三个字符组成的字符串（例如`"RXXLRXRXL"`）中进行移动操作。一次移动操作指用一个 `"LX"` 替换一个 `"XL"`，或者用一个 `"XR"` 替换一个 `"RX"`。现给定起始字符串 `start` 和结束字符串 `result`，请编写代码，当且仅当存在一系列移动操作使得 `start` 可以转换成 `result` 时， 返回 `True`。

**示例 1：**

```
输入：start = "RXXLRXRXL", result = "XRLXXRRLX"
输出：true
解释：通过以下步骤我们可以将 start 转化为 result：
RXXLRXRXL ->
XRXLRXRXL ->
XRLXRXRXL ->
XRLXXRRXL ->
XRLXXRRLX
```

**示例 2：**

```
输入：start = "X", result = "L"
输出：false
```

**提示：**

- `1 <= start.length <= 104`
- `start.length == result.length`
- `start` 和 `result` 都只包含 `'L'`, `'R'` 或 `'X'`。

## English Statement

In a string composed of `'L'`, `'R'`, and `'X'` characters, like `"RXXLRXRXL"`, a move consists of either replacing one occurrence of `"XL"` with `"LX"`, or replacing one occurrence of `"RX"` with `"XR"`. Given the starting string `start` and the ending string `result`, return `True` if and only if there exists a sequence of moves to transform `start` to `result`.

**Example 1:**

```
Input: start = "RXXLRXRXL", result = "XRLXXRRLX"
Output: true
Explanation: We can transform start to result following these steps:
RXXLRXRXL ->
XRXLRXRXL ->
XRLXRXRXL ->
XRLXXRRXL ->
XRLXXRRLX
```

**Example 2:**

```
Input: start = "X", result = "L"
Output: false
```

**Constraints:**

- `1 <= start.length <= 104`
- `start.length == result.length`
- Both `start` and `result` will only consist of characters in `'L'`, `'R'`, and `'X'`.

## Hints

- Think of the L and R's as people on a horizontal line, where X is a space. The people can't cross each other, and also you can't go from XRX to RXX.

## Similar Questions

- [移动片段得到字符串](https://leetcode.cn/problems/move-pieces-to-obtain-a-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def canTransform(self, start: str, result: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canTransform(string start, string result) {
        
    }
};
```

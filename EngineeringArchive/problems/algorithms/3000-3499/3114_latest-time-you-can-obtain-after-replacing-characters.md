---
id: "3114"
slug: "latest-time-you-can-obtain-after-replacing-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","enumeration"]
ac_rate: 39.952014928688854
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/latest-time-you-can-obtain-after-replacing-characters/"
leetcode_com_url: "https://leetcode.com/problems/latest-time-you-can-obtain-after-replacing-characters/"
---

# 3114. 替换字符可以得到的最晚时间 / Latest Time You Can Obtain After Replacing Characters

## 中文题目

给你一个字符串 `s`，表示一个 12 小时制的时间格式，其中一些数字（可能没有）被 `"?"` 替换。

12 小时制时间格式为 `"HH:MM"` ，其中 `HH` 的取值范围为 `00` 至 `11`，`MM` 的取值范围为 `00` 至 `59`。最早的时间为 `00:00`，最晚的时间为 `11:59`。

你需要将 `s` 中的 **所有** `"?"` 字符替换为数字，使得结果字符串代表的时间是一个 **有效** 的 12 小时制时间，并且是可能的 **最晚** 时间。

返回结果字符串。

**示例 1：**

**输入：** s = "1?:?4"

**输出：** "11:54"

**解释：** 通过替换 `"?"` 字符，可以得到的最晚12小时制时间是 `"11:54"`。

**示例 2：**

**输入：** s = "0?:5?"

**输出：** "09:59"

**解释：** 通过替换 `"?"` 字符，可以得到的最晚12小时制时间是 `"09:59"`。

**提示：**

- `s.length == 5`
- `s[2]` 是字符 `":"`
- 除 `s[2]` 外，其他字符都是数字或 `"?"`
- 输入保证在替换 `"?"` 字符后至少存在一个介于 `"00:00"` 和 `"11:59"` 之间的时间。

## English Statement

You are given a string `s` representing a 12-hour format time where some of the digits (possibly none) are replaced with a `"?"`.

12-hour times are formatted as `"HH:MM"`, where `HH` is between `00` and `11`, and `MM` is between `00` and `59`. The earliest 12-hour time is `00:00`, and the latest is `11:59`.

You have to replace **all** the `"?"` characters in `s` with digits such that the time we obtain by the resulting string is a **valid** 12-hour format time and is the **latest** possible.

Return *the resulting string*.

**Example 1:**

**Input:** s = "1?:?4"

**Output:** "11:54"

**Explanation:** The latest 12-hour format time we can achieve by replacing `"?"` characters is `"11:54"`.

**Example 2:**

**Input:** s = "0?:5?"

**Output:** "09:59"

**Explanation:** The latest 12-hour format time we can achieve by replacing `"?"` characters is `"09:59"`.

**Constraints:**

- `s.length == 5`
- `s[2]` is equal to the character `":"`.
- All characters except `s[2]` are digits or `"?"` characters.
- The input is generated such that there is **at least** one time between `"00:00"` and `"11:59"` that you can obtain after replacing the `"?"` characters.

## Hints

- Try using a brute force approach.
- Iterate over all possible times that can be generated from the string and find the latest one.

## Similar Questions

- [替换隐藏数字得到的最晚时间](https://leetcode.cn/problems/latest-time-by-replacing-hidden-digits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findLatestTime(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string findLatestTime(string s) {
        
    }
};
```

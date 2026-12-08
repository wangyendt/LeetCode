---
id: "2678"
slug: "number-of-senior-citizens"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 79.01056311269853
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-senior-citizens/"
leetcode_com_url: "https://leetcode.com/problems/number-of-senior-citizens/"
---

# 2678. 老人的数目 / Number of Senior Citizens

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `details` 。`details` 中每个元素都是一位乘客的信息，信息用长度为 `15` 的字符串表示，表示方式如下：

- 前十个字符是乘客的手机号码。
- 接下来的一个字符是乘客的性别。
- 接下来两个字符是乘客的年龄。
- 最后两个字符是乘客的座位号。

请你返回乘客中年龄 **严格大于 60 岁** 的人数。

**示例 1：**

```
输入：details = ["7868190130M7522","5303914400F9211","9273338290F4010"]
输出：2
解释：下标为 0 ，1 和 2 的乘客年龄分别为 75 ，92 和 40 。所以有 2 人年龄大于 60 岁。
```

**示例 2：**

```
输入：details = ["1313579440F2036","2921522980M5644"]
输出：0
解释：没有乘客的年龄大于 60 岁。
```

**提示：**

- `1 <= details.length <= 100`
- `details[i].length == 15`
- `details[i]` 中的数字只包含 `'0'` 到 `'9'` 。
- `details[i][10]` 是 `'M'` ，`'F'` 或者 `'O'` 之一。
- 所有乘客的手机号码和座位号互不相同。

## English Statement

You are given a **0-indexed** array of strings `details`. Each element of `details` provides information about a given passenger compressed into a string of length `15`. The system is such that:

- The first ten characters consist of the phone number of passengers.
- The next character denotes the gender of the person.
- The following two characters are used to indicate the age of the person.
- The last two characters determine the seat allotted to that person.

Return *the number of passengers who are **strictly** **more than 60 years old**.*

**Example 1:**

```
Input: details = ["7868190130M7522","5303914400F9211","9273338290F4010"]
Output: 2
Explanation: The passengers at indices 0, 1, and 2 have ages 75, 92, and 40. Thus, there are 2 people who are over 60 years old.
```

**Example 2:**

```
Input: details = ["1313579440F2036","2921522980M5644"]
Output: 0
Explanation: None of the passengers are older than 60.
```

**Constraints:**

- `1 <= details.length <= 100`
- `details[i].length == 15`
- `details[i] consists of digits from '0' to '9'.`
- `details[i][10] is either 'M' or 'F' or 'O'.`
- The phone numbers and seat numbers of the passengers are distinct.

## Hints

- Convert the value at index 11 and 12 to a numerical value.
- The age of the person at index i is equal to details\[i\]\[11\]\*10+details\[i\]\[12\].

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSeniors(self, details: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSeniors(vector<string>& details) {
        
    }
};
```

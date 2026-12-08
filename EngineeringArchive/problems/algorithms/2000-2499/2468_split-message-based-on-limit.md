---
id: "2468"
slug: "split-message-based-on-limit"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","enumeration"]
ac_rate: 45.25164113785558
likes: 17
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/split-message-based-on-limit/"
leetcode_com_url: "https://leetcode.com/problems/split-message-based-on-limit/"
---

# 2468. 根据限制分割消息 / Split Message Based on Limit

## 中文题目

给你一个字符串 `message` 和一个正整数 `limit` 。

你需要根据 `limit` 将 `message` **分割** 成一个或多个 **部分** 。每个部分的结尾都是 `"<a/b>"` ，其中 `"b"` 用分割出来的总数 **替换**， `"a"` 用当前部分所在的编号 **替换** ，编号从 `1` 到 `b` 依次编号。除此以外，除了最后一部分长度 **小于等于** `limit` 以外，其他每一部分（包括结尾部分）的长度都应该 **等于** `limit` 。

你需要确保分割后的结果数组，删掉每部分的结尾并 **按顺序** 连起来后，能够得到 `message` 。同时，结果数组越短越好。

请你返回 `message` 分割后得到的结果数组。如果无法按要求分割 `message` ，返回一个空数组。

**示例 1：**

```
输入：message = "this is really a very awesome message", limit = 9
输出：["thi<1/14>","s i<2/14>","s r<3/14>","eal<4/14>","ly <5/14>","a v<6/14>","ery<7/14>"," aw<8/14>","eso<9/14>","me<10/14>"," m<11/14>","es<12/14>","sa<13/14>","ge<14/14>"]
解释：
前面 9 个部分分别从 message 中得到 3 个字符。
接下来的 5 个部分分别从 message 中得到 2 个字符。
这个例子中，包含最后一个部分在内，每个部分的长度都为 9 。
可以证明没有办法分割成少于 14 个部分。
```

**示例 2：**

```
输入：message = "short message", limit = 15
输出：["short mess<1/2>","age<2/2>"]
解释：
在给定限制下，字符串可以分成两个部分：
- 第一个部分包含 10 个字符，长度为 15 。
- 第二个部分包含 3 个字符，长度为 8 。
```

**提示：**

- `1 <= message.length <= 104`
- `message` 只包含小写英文字母和 `' '` 。
- `1 <= limit <= 104`

## English Statement

You are given a string, `message`, and a positive integer, `limit`.

You must **split** `message` into one or more **parts** based on `limit`. Each resulting part should have the suffix `"<a/b>"`, where `"b"` is to be **replaced** with the total number of parts and `"a"` is to be **replaced** with the index of the part, starting from `1` and going up to `b`. Additionally, the length of each resulting part (including its suffix) should be **equal** to `limit`, except for the last part whose length can be **at most** `limit`.

The resulting parts should be formed such that when their suffixes are removed and they are all concatenated **in order**, they should be equal to `message`. Also, the result should contain as few parts as possible.

Return *the parts* `message` *would be split into as an array of strings*. If it is impossible to split `message` as required, return *an empty array*.

**Example 1:**

```
Input: message = "this is really a very awesome message", limit = 9
Output: ["thi<1/14>","s i<2/14>","s r<3/14>","eal<4/14>","ly <5/14>","a v<6/14>","ery<7/14>"," aw<8/14>","eso<9/14>","me<10/14>"," m<11/14>","es<12/14>","sa<13/14>","ge<14/14>"]
Explanation:
The first 9 parts take 3 characters each from the beginning of message.
The next 5 parts take 2 characters each to finish splitting message. 
In this example, each part, including the last, has length 9. 
It can be shown it is not possible to split message into less than 14 parts.
```

**Example 2:**

```
Input: message = "short message", limit = 15
Output: ["short mess<1/2>","age<2/2>"]
Explanation:
Under the given constraints, the string can be split into two parts: 
- The first part comprises of the first 10 characters, and has a length 15.
- The next part comprises of the last 3 characters, and has a length 8.
```

**Constraints:**

- `1 <= message.length <= 104`
- `message` consists only of lowercase English letters and `' '`.
- `1 <= limit <= 104`

## Hints

- Could you solve the problem if you knew how many digits the total number of parts has?
- Try all possible lengths of the total number of parts, and see if the string can be split such that the total number of parts has that length.
- Binary search can be used for each part length to find the precise number of parts needed.

## Similar Questions

- [文本左右对齐](https://leetcode.cn/problems/text-justification/) (Hard)
- [搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix/) (Medium)
- [屏幕可显示句子的数量](https://leetcode.cn/problems/sentence-screen-fitting/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def splitMessage(self, message: str, limit: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> splitMessage(string message, int limit) {
        
    }
};
```

---
id: "2284"
slug: "sender-with-largest-word-count"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 58.4983164983165
likes: 17
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sender-with-largest-word-count/"
leetcode_com_url: "https://leetcode.com/problems/sender-with-largest-word-count/"
---

# 2284. 最多单词数的发件人 / Sender With Largest Word Count

## 中文题目

给你一个聊天记录，共包含 `n` 条信息。给你两个字符串数组 `messages` 和 `senders` ，其中 `messages[i]` 是 `senders[i]` 发出的一条 **信息** 。

一条 **信息** 是若干用单个空格连接的 **单词** ，信息开头和结尾不会有多余空格。发件人的 **单词计数** 是这个发件人总共发出的 **单词数** 。注意，一个发件人可能会发出多于一条信息。

请你返回发出单词数 **最多** 的发件人名字。如果有多个发件人发出最多单词数，请你返回 **字典序** 最大的名字。

**注意：**

- 字典序里，大写字母小于小写字母。
- `"Alice"` 和 `"alice"` 是不同的名字。

**示例 1：**

```
输入：messages = ["Hello userTwooo","Hi userThree","Wonderful day Alice","Nice day userThree"], senders = ["Alice","userTwo","userThree","Alice"]
输出："Alice"
解释：Alice 总共发出了 2 + 3 = 5 个单词。
userTwo 发出了 2 个单词。
userThree 发出了 3 个单词。
由于 Alice 发出单词数最多，所以我们返回 "Alice" 。
```

**示例 2：**

```
输入：messages = ["How is leetcode for everyone","Leetcode is useful for practice"], senders = ["Bob","Charlie"]
输出："Charlie"
解释：Bob 总共发出了 5 个单词。
Charlie 总共发出了 5 个单词。
由于最多单词数打平，返回字典序最大的名字，也就是 Charlie 。
```

**提示：**

- `n == messages.length == senders.length`
- `1 <= n <= 104`
- `1 <= messages[i].length <= 100`
- `1 <= senders[i].length <= 10`
- `messages[i]` 包含大写字母、小写字母和 `' '` 。
- `messages[i]` 中所有单词都由 **单个空格** 隔开。
- `messages[i]` 不包含前导和后缀空格。
- `senders[i]` 只包含大写英文字母和小写英文字母。

## English Statement

You have a chat log of `n` messages. You are given two string arrays `messages` and `senders` where `messages[i]` is a **message** sent by `senders[i]`.

A **message** is list of **words** that are separated by a single space with no leading or trailing spaces. The **word count** of a sender is the total number of **words** sent by the sender. Note that a sender may send more than one message.

Return *the sender with the **largest** word count*. If there is more than one sender with the largest word count, return *the one with the **lexicographically largest** name*.

**Note:**

- Uppercase letters come before lowercase letters in lexicographical order.
- `"Alice"` and `"alice"` are distinct.

**Example 1:**

```
Input: messages = ["Hello userTwooo","Hi userThree","Wonderful day Alice","Nice day userThree"], senders = ["Alice","userTwo","userThree","Alice"]
Output: "Alice"
Explanation: Alice sends a total of 2 + 3 = 5 words.
userTwo sends a total of 2 words.
userThree sends a total of 3 words.
Since Alice has the largest word count, we return "Alice".
```

**Example 2:**

```
Input: messages = ["How is leetcode for everyone","Leetcode is useful for practice"], senders = ["Bob","Charlie"]
Output: "Charlie"
Explanation: Bob sends a total of 5 words.
Charlie sends a total of 5 words.
Since there is a tie for the largest word count, we return the sender with the lexicographically larger name, Charlie.
```

**Constraints:**

- `n == messages.length == senders.length`
- `1 <= n <= 104`
- `1 <= messages[i].length <= 100`
- `1 <= senders[i].length <= 10`
- `messages[i]` consists of uppercase and lowercase English letters and `' '`.
- All the words in `messages[i]` are separated by **a single space**.
- `messages[i]` does not have leading or trailing spaces.
- `senders[i]` consists of uppercase and lowercase English letters only.

## Hints

- The number of words in a message is equal to the number of spaces + 1.
- Use a hash map to count the total number of words from each sender.

## Similar Questions

- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)
- [前K个高频单词](https://leetcode.cn/problems/top-k-frequent-words/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestWordCount(self, messages: List[str], senders: List[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestWordCount(vector<string>& messages, vector<string>& senders) {
        
    }
};
```

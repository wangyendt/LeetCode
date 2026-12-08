---
id: "443"
slug: "string-compression"
difficulty: "Medium"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 51.14576403687793
likes: 463
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/string-compression/"
leetcode_com_url: "https://leetcode.com/problems/string-compression/"
---

# 443. 压缩字符串 / String Compression

## 中文题目

给你一个字符数组 `chars` ，请使用下述算法压缩：

从一个空字符串 `s` 开始。对于 `chars` 中的每组 **连续重复字符** ：

- 如果这一组长度为 `1` ，则将字符追加到 `s` 中。
- 否则，需要向 `s` 追加字符，后跟这一组的长度。

压缩后得到的字符串 `s` **不应该直接返回** ，需要转储到字符数组 `chars` 中。需要注意的是，如果组长度为 `10` 或 `10` 以上，则在 `chars` 数组中会被拆分为多个字符。

请在 **修改完输入数组后** ，返回该数组的新长度。

你必须设计并实现一个只使用常量额外空间的算法来解决此问题。

**注意：**数组中超出返回长度的字符无关紧要，应予忽略。

**示例 1：**

```
输入：chars = ["a","a","b","b","c","c","c"]
输出：6
解释：分组是 "aa"、"bb" 和 "ccc"，压缩为 "a2b2c3"。
在原地修改输入数组之后，chars 的前 6 个字符应为 ["a","2","b","2","c","3"]。
```

**示例 2：**

```
输入：chars = ["a"]
输出：1
解释：唯一的组是 "a"，因为它是一个单独的字符，所以保持不变。
在原地修改输入数组后，chars 的第一个字符应为 ["a"]。
```

**示例 3：**

```
输入：chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
输出：4
解释：分组是 "a" 和 "bbbbbbbbbbbb"，压缩为"ab12"。
在对输入数组进行原地修改后，chars 的前 4 个字符应为 ["a","b","1","2"]。
```

**提示：**

- `1 <= chars.length <= 2000`
- `chars[i]` 可以是小写英文字母、大写英文字母、数字或符号

## English Statement

Given an array of characters `chars`, compress it using the following algorithm:

Begin with an empty string `s`. For each group of **consecutive repeating characters** in `chars`:

- If the group's length is `1`, append the character to `s`.
- Otherwise, append the character followed by the group's length.

The compressed string `s` **should not be returned separately**, but instead, be stored **in the input character array `chars`**. Note that group lengths that are `10` or longer will be split into multiple characters in `chars`.

After you are done **modifying the input array,** return *the new length of the array*.

You must write an algorithm that uses only constant extra space.

**Note:** The characters in the array beyond the returned length do not matter and should be ignored.

**Example 1:**

```
Input: chars = ["a","a","b","b","c","c","c"]
Output: 6
Explanation: The groups are "aa", "bb", and "ccc". This compresses to "a2b2c3".
After modifying the input array in-place, the first 6 characters of chars should be ["a","2","b","2","c","3"].
```

**Example 2:**

```
Input: chars = ["a"]
Output: 1
Explanation: The only group is "a", which remains uncompressed since it is a single character.
After modifying the input array in-place, the first character of chars should be ["a"].
```

**Example 3:**

```
Input: chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]
Output: 4
Explanation: The groups are "a" and "bbbbbbbbbbbb". This compresses to "ab12".
After modifying the input array in-place, the first 4 characters of chars should be ["a","b","1","2"].
```

**Constraints:**

- `1 <= chars.length <= 2000`
- `chars[i]` is a lowercase English letter, uppercase English letter, digit, or symbol.

## Hints

- How do you know if you are at the end of a consecutive group of characters?

## Similar Questions

- [外观数列](https://leetcode.cn/problems/count-and-say/) (Medium)
- [字符串的编码与解码](https://leetcode.cn/problems/encode-and-decode-strings/) (Medium)
- [迭代压缩字符串](https://leetcode.cn/problems/design-compressed-string-iterator/) (Easy)
- [解压缩编码列表](https://leetcode.cn/problems/decompress-run-length-encoded-list/) (Easy)
- [压缩字符串 III](https://leetcode.cn/problems/string-compression-iii/) (Medium)
- [字符串的更好压缩](https://leetcode.cn/problems/better-compression-of-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def compress(self, chars: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int compress(vector<char>& chars) {
        
    }
};
```

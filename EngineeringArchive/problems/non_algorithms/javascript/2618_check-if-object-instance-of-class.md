---
id: "2618"
slug: "check-if-object-instance-of-class"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 34.999526649626056
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-object-instance-of-class/"
leetcode_com_url: "https://leetcode.com/problems/check-if-object-instance-of-class/"
---

# 2618. 检查是否是类的对象实例 / Check if Object Instance of Class

## 中文题目

请你编写一个函数，检查给定的值是否是给定类或超类的实例。

可以传递给函数的数据类型没有限制。例如，值或类可能是 `undefined` 。

**示例 1：**

```
输入：func = () => checkIfInstance(new Date(), Date)
输出：true
解释：根据定义，Date 构造函数返回的对象是 Date 的一个实例。
```

**示例 2：**

```
输入：func = () => { class Animal {}; class Dog extends Animal {}; return checkIfInstance(new Dog(), Animal); }
输出：true
解释：
class Animal {};
class Dog extends Animal {};
checkIfInstanceOf(new Dog(), Animal); // true

Dog 是 Animal 的子类。因此，Dog 对象同时是 Dog 和 Animal 的实例。
```

**示例 3：**

```
输入：func = () => checkIfInstance(Date, Date)
输出：false
解释：日期的构造函数在逻辑上不能是其自身的实例。
```

**示例 4：**

```
输入：func = () => checkIfInstance(5, Number)
输出：true
解释：5 是一个 Number。注意，"instanceof" 关键字将返回 false。
```

## English Statement

Write a function that checks if a given value is an instance of a given class or superclass. For this problem, an object is considered an instance of a given class if that object has access to that class's methods.

There are no constraints on the data types that can be passed to the function. For example, the value or the class could be `undefined`.

**Example 1:**

```
Input: func = () => checkIfInstanceOf(new Date(), Date)
Output: true
Explanation: The object returned by the Date constructor is, by definition, an instance of Date.
```

**Example 2:**

```
Input: func = () => { class Animal {}; class Dog extends Animal {}; return checkIfInstanceOf(new Dog(), Animal); }
Output: true
Explanation:
class Animal {};
class Dog extends Animal {};
checkIfInstanceOf(new Dog(), Animal); // true

Dog is a subclass of Animal. Therefore, a Dog object is an instance of both Dog and Animal.
```

**Example 3:**

```
Input: func = () => checkIfInstanceOf(Date, Date)
Output: false
Explanation: A date constructor cannot logically be an instance of itself.
```

**Example 4:**

```
Input: func = () => checkIfInstanceOf(5, Number)
Output: true
Explanation: 5 is a Number. Note that the "instanceof" keyword would return false. However, it is still considered an instance of Number because it accesses the Number methods. For example "toFixed()".
```

## Hints

- In Javascript, inheritance is achieved with the prototype chain.
- You can get the prototype of an object with the Object.getPrototypeOf(obj) function. Alternatively, you can code obj\['\_\_proto\_\_'\].
- You can compare an object's \_\_proto\_\_ with classFunction.prototype.
- Traverse the entire prototype chain until you find a match.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._

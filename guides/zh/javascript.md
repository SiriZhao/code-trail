# JavaScript 编程练习，数组求和与保留零分

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/javascript.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/javascript-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/javascript-zh.png" width="100%" alt="CodeTrail 码途 · 零分和缺考一样吗？ 先练数组求和，再比较两种默认值"></a>

**[练习数组求和](https://sirizhao.github.io/code-trail/?lang=zh#/practice/javascript-join)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/javascript/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/javascript-zh.png)

先试一个没有歧义的 0，再遇到一个容易被误解的 0。

## 0 人上车，也要算这一站

[打开 JavaScript 两站客流](https://sirizhao.github.io/code-trail/?lang=zh#/practice/javascript-join)。找到 `function solve(a)` 里的 `return 0`，只换成下面这一行。原程序已经负责把一行文字转成数，保留后面的代码。

~~~js
return a[0] + a[1]
~~~

把 `0 9` 放进 **自定义输入**，点 **运行**，应该看到 9。换成 `8 5` 得到 13。先检查样例，再提交测试，整组是 **6/6**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/javascript-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/javascript-join-zh.png" width="100%" alt="JavaScript 数组求和后的本地测试结果"></a>

如果你在别处试过 `"8" + "5"`，结果是文字 `85`。这里题目的 `Number` 已把每一项转成数字，所以加号做的是算术加法。

## 没有成绩和得了零分一样吗？

[打开 JavaScript 备选成绩题](https://sirizhao.github.io/code-trail/learn/javascript/)。某位同学考了 0 分。把两行写法分别遮住一半，先猜答案。

~~~js
0 || 60
0 ?? 60
~~~

`||` 会把 0 当成假值，第一行就选了 60。`??` 只在左边是 `null` 或 `undefined` 时选右边，所以第二行保留了 0。题目问的是第二行。

**再试试缺考**　若左边换成 `null`，两个表达式都会得到 60。在成绩单里，先弄清 0 是真实分数还是用来代替空缺的记号，再决定规则。

[继续做三步推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/javascript?task=pen-javascript-nullish) · [零分钟的提交算不算](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-javascript-duration)

---

[下一页 · 什么叫样例通过？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/terms.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)

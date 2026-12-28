# C 语言刷题入门，从 printf 输出到两数相加

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/c.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/c-zh.png" width="100%" alt="CodeTrail 码途 · 第 9 个字符，差在哪？ 学会看提示，再独立做一道加法"></a>

**[做第一道 C 题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/c/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/c-zh.png)

在课程里，你可以让电脑说任何话。练习题则有具体要求。先读题面上的**输出**，看清楚要显示的内容，再动代码。

## 第一道，把一句话写对

[打开第一段输出](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world)。这道题没有输入。电脑上先看左边题面，再看右边代码。手机上先看 **题目**，再点 **代码**。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-problem-zh.png" width="100%" alt="原题要求与初始 C 程序并排显示"></a>

1. 点 **运行**。初始代码会输出 `Hello, C!`。
2. 点 **运行样例**。题面要求的是 `Hello, C·Path!`。逗号后的空格占一格，`C` 后面还有一个中点。可以复制这段文字。
3. 找到原有的 `printf` 行，把引号里的问候换掉。保留原来的换行和分号。重新跑样例，再点 **提交本地测试**。

[第一次没通过时的对照](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-zh.png) · [修改后的 1/1](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-solved-zh.png)

## 第二道，让程序自己算

[打开两数相加](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers)。在程序里找 `scanf`。它会读入两个整数，分别放进 `a` 和 `b`。在这一行之后、`return 0;` 之前添上下面这一行。

~~~c
printf("%d\n", a + b);
~~~

`%d` 是留给整数的位置。填入 `3 5` 再点 **运行**，那个位置会显示 `8`。这次只填两个数和空格，不要把加号填到输入框。换成 `-2 7`，再换成 `0 0`。预测分别是 5 和 0，最后提交检查全部 5 组。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-sum-zh.png" width="100%" alt="C 程序读取两个数、输出它们的和，通过五组测试"></a>

**如果错误指向下一行**　先检查上一行结尾是不是漏了 `;`。这件事值得单独[跟着错误截图试一次](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/debugging.md)。

[开始 C 语言十二讲](https://sirizhao.github.io/code-trail/?lang=zh#/plans/c?language=c) · [C 指针自测](https://sirizhao.github.io/code-trail/learn/c/)

---

[下一页 · 为什么只过了 1 组？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/python.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)

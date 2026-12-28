# C 语言入门第一课，在线运行 Hello World 并修改输出

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/first-program.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-zh.png" width="100%" alt="CodeTrail 码途 · 两句话，怎么变一行？ 运行你的第一段 C 语言程序"></a>

**[运行第一课](https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/first-program/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-zh.png)

第一次遇到一整屏符号，先只看双引号里的词。你可以亲手改掉它，出错了也能还原。

## 运行之前先猜

[打开 C 语言第一课](https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1)。先数代码里有几处 `printf`。它负责输出文字。猜一猜，屏幕上会出现几行字？点 **运行示例** 核对。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-original-zh.png" width="100%" alt="原始程序运行后，Hello! 和 Welcome! 各占一行"></a>

## 只改一个词

找到 `Hello!`，只把 `Hello` 改成 `Hi`。别动两侧的直引号和行末分号。再运行，屏幕的第二行应保持不变。

~~~c
printf("Hi!\n");
printf("Welcome!\n");
~~~

[看改动后的截图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-hi-zh.png)。程序从 `main` 里面开始执行，先做第一条输出指令，再做第二条。这里的 `\n` 是一条换行指令。它写在引号里，屏幕上却看不到这两个字符。

## 让两行变一行

删掉第一处 `\n`，保留第二处。再运行，你应该看到 `Hi!Welcome!`。想让两个词间隔一个空格，可以在 `Hi!` 后面、右引号前敲一次空格。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce), (min-width: 768px) and (max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-zh.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-zh.png"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-zh.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-zh.gif" width="100%" alt="C 语言第一课实录。把 Hello 换成 Hi，删除第一个换行，观察两行如何变成一行，再还原示例。点击动手试试"></picture></a>

**试完怎么恢复？** 点 **还原示例**，再点 **运行示例**。如果刚才故意打乱了括号，可以用这一步重新开始。

**给自己出一道题**　第一行显示 `Red`，第二行显示 `Blue`。试着在运行前就说出哪个换行最关键。

[准备好了，交第一道 C 语言题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world)

---

[下一页 · 第 9 个字符，差在哪？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/c.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)

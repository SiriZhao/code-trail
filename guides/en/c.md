# C exercises for beginners, from printf to adding two integers

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/c.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/c-en.png" width="100%" alt="CodeTrail · Spot the first mismatch Read the feedback. Try a sum."></a>

**[Try the C problem](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/c/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/c-en.png)

In a lesson, the computer can say anything you want. An exercise asks for a particular result. Read the **Output** section first so you know what the program should display.

## One greeting, exactly as requested

[Open Your first output](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world). It takes no input. On a computer, read the question on the left and the code on the right. On a phone, use **Problem**, then **Code**.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-problem-en.png" width="100%" alt="The requested greeting beside the starter C program"></a>

1. Choose **Run**. The starter prints `Hello, C!`.
2. Choose **Run examples**. The task needs `Hello, C·Path!`. Count the space after the comma and notice the middle dot after `C`. You can copy the greeting.
3. Edit the greeting inside the existing `printf` line. Keep the line break and semicolon. Run the examples again, then choose **Submit tests**.

[See the mismatch](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-en.png) · [Check the passing 1/1 result](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-solved-en.png)

## Let the numbers change

[Open the sum exercise](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers). Find `scanf` in the program. It reads two integers into `a` and `b`. Add this line after that statement and before `return 0;`.

~~~c
printf("%d\n", a + b);
~~~

The `%d` leaves a place for an integer. Enter `3 5` and choose **Run**. The sum `8` should appear there. Type the two numbers with a space between them. The plus sign belongs in the code. Try `-2 7`, then `0 0`. Expect 5 and 0. Submit to check all five cases.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-sum-en.png" width="100%" alt="The C program reads two numbers, prints their sum and passes five cases"></a>

**If an error points at the next line**, check the previous line for a missing `;`. You can [follow the error screenshot](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/debugging.md) to see why.

[Follow the C plan](https://sirizhao.github.io/code-trail/?lang=en#/plans/c?language=c) · [Take the pointer quiz](https://sirizhao.github.io/code-trail/learn/en/c/)

---

[Next · Why did only one pass?](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/python.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)

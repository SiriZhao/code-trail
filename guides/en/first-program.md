# Your first C program in a browser, one line at a time

[CodeTrail home](https://github.com/SiriZhao/code-trail/blob/showcase/README.md) · [Beginner guides](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md) · [Lab book PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) · [中文](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/first-program.md)

<a href="https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-en.png" width="100%" alt="CodeTrail · What joins two lines? Run your first C program."></a>

**[Run the lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1)** · [Read and check yourself](https://sirizhao.github.io/code-trail/guides/en/first-program/) · [Download this image](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-en.png)

A first program can look like a wall of symbols. Start with the words inside the quotation marks. You can change them, run the result and reset the example at any time.

## Predict before you run

[Open the first C lesson](https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1). Count the calls to `printf`. Each one writes text. How many lines will appear? Choose **Run example** to check.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-original-en.png" width="100%" alt="The original program puts Hello! and Welcome! on separate lines"></a>

## Edit one word

Find `Hello!` and replace only `Hello` with `Hi`. Keep the straight quotes and the semicolon at the end. Run it again. The second greeting should stay the same.

~~~c
printf("Hi!\n");
printf("Welcome!\n");
~~~

[Compare your screen](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-hi-en.png). This program starts inside `main`. It runs the first printing instruction and then the next. The `\n` inside the quotes tells the computer to start a new line. The two characters themselves never appear on screen.

## Join the lines

Remove the first `\n` and keep the second one. Run it and look for `Hi!Welcome!`. To leave a space between the words, type one after `Hi!` and before the closing quote.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-en.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-en.png"><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-en.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-en.gif" width="100%" alt="The first C lesson. Replace Hello with Hi, remove the first line break and reset the example. Click to try it."></picture></a>

**How do I undo the experiment?** Choose **Reset example**, then **Run example**. This is a good way to start over if you’ve lost a bracket.

**Make up your own exercise.** Display `Red` on the first line and `Blue` on the next. Which line break matters most?

[Ready to submit a C exercise?](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world)

---

[Next · Spot the first mismatch](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/c.md) · [Quiz cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Subject list](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md)

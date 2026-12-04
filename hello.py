#!/usr/bin/env python3
"""猜数字小游戏：电脑想好一个 1 到 100 的数字，你来猜。"""

import random


def guess_number() -> None:
    secret = random.randint(1, 100)
    attempts = 0

    print("我已经想好了一个 1 到 100 之间的数字，来猜猜看吧！")

    while True:
        raw = input("请输入你的猜测（输入 q 退出）：").strip()
        if raw.lower() == "q":
            print(f"游戏结束，答案是 {secret}。")
            return

        try:
            guess = int(raw)
        except ValueError:
            print("请输入一个有效的数字。")
            continue

        if not 1 <= guess <= 100:
            print("数字需要在 1 到 100 之间。")
            continue

        attempts += 1
        if guess < secret:
            print("太小了，再大一点！")
        elif guess > secret:
            print("太大了，再小一点！")
        else:
            print(f"恭喜你，猜中了！答案是 {secret}，你一共猜了 {attempts} 次。")
            return


if __name__ == "__main__":
    guess_number()

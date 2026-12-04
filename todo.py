#!/usr/bin/env python3
"""命令行待办清单：添加、查看、完成、删除任务，数据保存在 todo.json。"""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("todo.json")


def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def show_menu():
    print("\n===== 待办清单 =====")
    print("1. 查看任务")
    print("2. 添加任务")
    print("3. 完成任务")
    print("4. 删除任务")
    print("0. 退出")


def list_tasks(tasks):
    if not tasks:
        print("目前还没有任务。")
        return
    print("\n当前任务：")
    for task in tasks:
        mark = "√" if task["done"] else " "
        print(f"  [{mark}] {task['id']}. {task['title']}")


def add_task(tasks):
    title = input("请输入任务内容：").strip()
    if not title:
        print("任务内容不能为空。")
        return
    new_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({"id": new_id, "title": title, "done": False})
    save_tasks(tasks)
    print(f"已添加任务 {new_id}。")


def find_task(tasks, task_id):
    return next((t for t in tasks if t["id"] == task_id), None)


def complete_task(tasks):
    try:
        task_id = int(input("请输入要完成的任务编号：").strip())
    except ValueError:
        print("请输入有效的数字。")
        return
    task = find_task(tasks, task_id)
    if not task:
        print("没有找到该任务。")
        return
    task["done"] = True
    save_tasks(tasks)
    print(f"已完成任务 {task_id}。")


def delete_task(tasks):
    try:
        task_id = int(input("请输入要删除的任务编号：").strip())
    except ValueError:
        print("请输入有效的数字。")
        return
    task = find_task(tasks, task_id)
    if not task:
        print("没有找到该任务。")
        return
    tasks.remove(task)
    save_tasks(tasks)
    print(f"已删除任务 {task_id}。")


def main():
    tasks = load_tasks()
    while True:
        show_menu()
        choice = input("请选择操作：").strip()
        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "0":
            print("再见！")
            break
        else:
            print("无效的选择，请重新输入。")


if __name__ == "__main__":
    main()

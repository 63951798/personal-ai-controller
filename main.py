"""Personal AI Controller 1.0 - 本地菜单原型。"""


def show_menu():
    """显示主菜单。"""
    print("\n" + "=" * 38)
    print("       PERSONAL AI CONTROLLER")
    print("=" * 38)
    print("1. Notion 知识库（尚未连接）")
    print("2. TickTick 任务（尚未连接）")
    print("3. AI 学习助手（尚未连接）")
    print("4. 系统说明")
    print("0. 退出程序")


def main():
    """程序入口。"""
    print("欢迎使用 Personal AI Controller！")
    while True:
        show_menu()
        choice = input("请输入选项编号：").strip()
        if choice == "1":
            print("Notion 模块尚未接入。")
        elif choice == "2":
            print("TickTick 模块尚未接入。")
        elif choice == "3":
            print("AI 助手模块尚未接入。")
        elif choice == "4":
            print("当前版本：1.0 本地菜单原型。暂未连接外部服务。")
        elif choice == "0":
            print("程序已退出。")
            break
        else:
            print("输入无效，请输入 0 到 4 之间的编号。")


if __name__ == "__main__":
    main()

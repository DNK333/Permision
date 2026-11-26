class Group:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, member_name):
        self.members.append(member_name)


def collect_members(group, count):
    print(f"\nДобавление участников в группу {group.name}:")

    while len(group.members) < count:
        number = len(group.members) + 1
        member_name = input(f"Введите имя участника {number} из {count}: ").strip()

        if not member_name:
            print("Имя не может быть пустым. Попробуйте еще раз.")
            continue

        if member_name in group.members:
            print("Такой участник уже добавлен в эту группу.")
            continue

        group.add_member(member_name)


def main():
    teacher_group = Group("Teacher")
    student_group = Group("Student")

    collect_members(teacher_group, 3)
    collect_members(student_group, 5)

    print("\nСостав групп:")
    for group in (teacher_group, student_group):
        print(f"\n{group.name} ({len(group.members)}):")
        for member in group.members:
            print(f"- {member}")


if __name__ == "__main__":
    main()

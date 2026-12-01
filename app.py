class Node:
    def __init__(self, roll):
        self.roll = roll
        self.left = None
        self.right = None


class BST:
    def insert(self, root, roll):
        if root is None:
            return Node(roll)

        if roll < root.roll:
            root.left = self.insert(root.left, roll)
        elif roll > root.roll:
            root.right = self.insert(root.right, roll)

        return root

    def search(self, root, roll):
        if root is None:
            return False

        if root.roll == roll:
            return True

        if roll < root.roll:
            return self.search(root.left, roll)

        return self.search(root.right, roll)

    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.roll, end=" ")
            self.inorder(root.right)


# Student records
students = []
root = None
bst = BST()


def search_student(roll):
    for i in range(len(students)):
        if students[i]["roll"] == roll:
            return i
    return -1


def main():
    global root

    while True:
        print("\n\n--- COLLEGE PLACEMENT SYSTEM ---")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Sort by Package")
        print("4. Search Student")
        print("5. Display Roll Numbers")
        print("0. Exit")

        ch = int(input("Enter Choice: "))

        if ch == 1:
            if len(students) == 50:
                print("Record Limit Reached!")
                continue

            roll = int(input("Enter Roll Number: "))

            if search_student(roll) != -1:
                print("Roll Number Already Exists!")
                continue

            name = input("Enter Name: ")
            package = float(input("Enter Package: "))

            students.append({
                "roll": roll,
                "name": name,
                "package": package
            })

            root = bst.insert(root, roll)
            print("Student Added Successfully!")

        elif ch == 2:
            if len(students) == 0:
                print("No Records Found!")
                continue

            for student in students:
                print(f"\n{student['roll']}  {student['name']}  "
                      f"{student['package']:.2f} LPA")

        elif ch == 3:
            for i in range(len(students) - 1):
                for j in range(len(students) - i - 1):
                    if students[j]["package"] < students[j + 1]["package"]:
                        students[j], students[j + 1] = (
                            students[j + 1], students[j]
                        )

            print("Students Sorted Successfully!")

        elif ch == 4:
            roll = int(input("Enter Roll Number: "))

            if bst.search(root, roll):
                i = search_student(roll)
                print("\nStudent Found!")
                print("Name:", students[i]["name"])
                print("Roll:", students[i]["roll"])
                print(f"Package: {students[i]['package']:.2f} LPA")
            else:
                print("Student Not Found!")

        elif ch == 5:
            print("Roll Numbers: ", end="")
            bst.inorder(root)
            print()

        elif ch == 0:
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


main()
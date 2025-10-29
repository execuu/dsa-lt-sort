import os


class Main:
    def __init__(self):
        self.array = []

    def shell_sort(self, arr):
        n = len(arr)
        gap = n // 2
        while gap > 0:
            for i in range(gap, n):
                temp = arr[i]
                j = i
                while j >= gap and arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    j -= gap
                arr[j] = temp
            gap //= 2
        return arr

    def load_array(self):
        if os.path.exists("array.txt"):
            with open("array.txt", "r") as file:
                self.array = file.read().splitlines()
        else:
            self.array = []

    def add_item(self, item):
        if not isinstance(item, str) or not item.strip():
            print("Error: Please enter a valid, non-empty name.")
            return
        self.array.append(item)
        with open("array.txt", "a") as file:
            file.write(item + "\n")
        print(f"'{item}' added to the list.")

    def save_sorted_array(self):
        with open("array.txt", "w") as file:
            for item in self.array:
                file.write(item + "\n")
        print("Sorted list saved to 'array.txt'")

    def reset_array(self):
        self.load_array()

    def view_array(self):
        if not self.array:
            print("The attendance list is empty.")
            return
        print("\nCurrent Attendance List:")
        for i, name in enumerate(self.array, start=1):
            print(f"{i}. {name}")

    def menu(self):
        self.load_array()
        while True:
            print("\nAttendance Alphabetical Sort (Shell Sort)")
            print("1. View Attendance List")
            print("2. Add Name")
            print("3. Sort Attendance Alphabetically")
            print("0. Exit")

            choice = input("Enter your choice (0–3): ").strip()

            if choice == "1":
                self.view_array()

            elif choice == "2":
                item = input("Enter a name to add: ").strip()
                self.add_item(item)

            elif choice == "3":
                if not self.array:
                    print("⚠️ The list is empty. Add names before sorting.")
                    continue

                print("\nSorting the list using Shell Sort...")
                self.shell_sort(self.array)
                print("Sorting complete!\n")
                self.view_array()

                save_choice = input("\nSave the sorted list? (y/n): ").lower().strip()
                if save_choice == "y":
                    self.save_sorted_array()
                elif save_choice == "n":
                    print("Changes not saved. Reloading original list...")
                    self.reset_array()
                else:
                    print("Invalid input. Returning to menu...")

            elif choice == "0":
                print("Exiting the program. Goodbye!")
                break

            else:
                print("❌ Invalid choice. Please enter 0–3.")


if __name__ == "__main__":
    app = Main()
    app.menu()

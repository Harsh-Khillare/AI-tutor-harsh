import os

base_dir = r"e:\compiler_project\test_cases"
os.makedirs(base_dir, exist_ok=True)

# File 1
with open(os.path.join(base_dir, "test_1_invisible_character.py"), "w") as f:
    f.write('class = "Computer Science"\nprint(class)\n')

# File 2
with open(os.path.join(base_dir, "test_2_out_of_bounds.c"), "w") as f:
    f.write('#include <stdio.h>\nint main() {\n    int numbers[3] = {1, 2, 3, 4, 5};\n    printf("%d", numbers[0]);\n    return 0;\n}\n')

# File 3
with open(os.path.join(base_dir, "test_3_python_scope.py"), "w") as f:
    f.write('counter = 0\ndef increment():\n    counter += 1\n    print(counter)\nincrement()\n')

# File 4
with open(os.path.join(base_dir, "test_4_pointer_deref.c"), "w") as f:
    f.write('#include <stdio.h>\nint main() {\n    int x = 10;\n    int *ptr = &x;\n    ptr = 20; // Should be *ptr = 20;\n    return 0;\n}\n')

# File 5 (math shadowing)
shadow_dir = os.path.join(base_dir, "shadow_test")
os.makedirs(shadow_dir, exist_ok=True)
with open(os.path.join(shadow_dir, "math.py"), "w") as f:
    f.write('import math\nresult = math.sqrt(16)\nprint(result)\n')

# File 6 Large C
c_padding = "// Padding line for large file simulation\n" * 680
with open(os.path.join(base_dir, "test_6_large_c_file.c"), "w") as f:
    f.write('#include <stdio.h>\n#include <string.h>\n\n')
    f.write(c_padding)
    f.write('''
struct Employee {
    int id;
    char name[50];
};

void process_employee() {
    struct Employee emp1;
    emp1.id = 101;
    // ERROR ON LINE 684: Trying to assign a string with '=' instead of strcpy
    emp1.name = "John Doe"; 
    printf("Processed %s", emp1.name);
}

int main() {
    process_employee();
    return 0;
}
''')

# File 7 Large Py
py_padding = "# Padding line to simulate large backend code\n" * 845
with open(os.path.join(base_dir, "test_7_large_py_file.py"), "w") as f:
    f.write('import json\nimport time\n\n')
    f.write(py_padding)
    f.write('''
class PaymentProcessor:
    def __init__(self):
        self.status = "active"
        self.balance = 1000

    def process_refund(self, amount):
        if self.status == "active":
            # ERROR ON LINE 850: Typo in the class attribute name
            self.balnce = self.balnce - amount
            return True
        return False

if __name__ == "__main__":
    processor = PaymentProcessor()
    processor.process_refund(50)
''')

print("Files generated successfully.")

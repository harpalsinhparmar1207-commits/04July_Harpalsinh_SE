Programming languages use different methods to convert human-readable code into instructions that a computer can understand and execute.
1. Python – Interpreted Language
Python generally executes code using an interpreter. Python first compiles the source code into bytecode, then the Python Virtual Machine (PVM) executes that bytecode.

Example (Python):
print("Hello, World!")print(10 + 20)



Output:
Hello, World!
30


In simple words: Python handles much of the execution process automatically. We can run a .py file directly using the Python interpreter.
2. C – Compiled Language
C uses a compiler to convert the source code into machine code before the program runs. The resulting executable file can then be executed by the computer.

Example (C):
#include <stdio.h>

int main() {
    printf("Hello, World!\n");
    printf("%d\n", 10 + 20);

    return 0;
}


Output:
Hello, World!
30


In simple words: First, we compile the C program using a compiler such as GCC. Then we run the generated executable file.
3. Java – Compiled and Interpreted (Hybrid Approach)
Java source code is compiled into bytecode by the Java compiler (javac). The Java Virtual Machine (JVM) executes the bytecode, often using interpretation and Just-In-Time (JIT) compilation.

Example (Java):
class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
        System.out.println(10 + 20);
    }
}


Output:
Hello, World!
30


In simple words: Java first converts source code into bytecode. The JVM then runs that bytecode, making Java programs portable across systems that have a compatible JVM.
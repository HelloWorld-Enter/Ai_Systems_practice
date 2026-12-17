import sys
import platform

print("Hello, AI Systems!")
print("Python版本:",sys.version)
print("Python解释器:",sys.executable)
print("操作系统:", platform.system())
print("系统架构:", platform.machine())

name = input("What's your name?")
name = name.strip()
print(f"hello,{name}")
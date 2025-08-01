from argvs import *
def greet():
    print("Hello! 👋")


def say_goodbye():
    print("Goodbye! 👋")


ar = argvs()
ar.add_param_list([
    ['greet', 1, greet],
    ['version', 1, ar.version],
    ['bye', 1, say_goodbye]
])

ar.init_all()

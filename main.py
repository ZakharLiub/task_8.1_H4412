# Task_1

# def hello():
#     print("Hello world")
#
# hello()

# Task_2

# class Helper:
#     def __init__(self, work):
#         self.work = work
#     def __call__(self, work):
#         return(f"I will help you with your "
#                f"{self.work}! Afterwards, "
#                f"I will help you with {work}")
#
# hlp = Helper("homework")
# print(hlp("cleaning"))

# Task_3

# def helper(work):
#     work_in_memory = work
#     def helper(work):
#         return (f"I will help you with {work_in_memory}"
#                 f"Afterwards, I will help you with {work}")
#     return helper
#
# hlp = helper("homework")
# print(hlp("cleaning"))

#Task_4

def checker(function):
    def checker(*args, **kwargs):
        try:
            result = function(*args, **kwargs)
        except Exception as e:
            print(e)
        else:
            print(result)
    return checker

def calculate(expression):
    return eval(expression)

calculate = checker(calculate)
calculate("6-8")


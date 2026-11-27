def log_task(label):
    def inner(fn):
        def run(x, y):
            ans = fn(x, y)
            print("==========================")
            print("Task:", label)
            print("Numbers:", x, "and", y)
            print("Answer:", ans)
            print("==========================")
            return ans
        return run
    return inner


@log_task("Addition")
def add_nums(x, y):
    return x + y


add_nums(5, 7)

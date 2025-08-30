import config


def print_return(func):
    def inner(*args, **kwargs):
        res = func(*args, **kwargs)
        if config.VERBOSE:
            print(res)
        return res

    return inner


def try_return_exception(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as ex:
            return f"Error: {ex}"

    return inner

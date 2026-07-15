def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("analysis started")
        rep = func(*args, **kwargs)
        print("analysis finished")
        return rep

    return wrapper


def my_generator(valid_data):
    for item in valid_data:
        yield item.seq_id

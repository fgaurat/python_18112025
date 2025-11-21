from functools import wraps

def call_say_hello(name):
    print("LOG", "avant", name)
    value = say_hello(name)
    print("LOG", "après", value)
    return value


def do_log(log_file):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            """Le wrapper"""
            print(f"LOG dans {log_file} AVANT", args, kwargs)
            value = func(*args, **kwargs)
            print(f"LOG dans {log_file} APRES", value)
            return value
        return wrapper
    return decorator

@do_log('logfile.log')
def say_hello(name: str):
    """Dire bonjour

    Args:
        name (str): le nom

    Returns:
        str: bonjour le nom
    """
    s = f"Hello {name}"
    return s


def main():
    h = say_hello("fred")
    print(h)

    print(say_hello.__name__)
    print(say_hello.__doc__)

if __name__ == '__main__':
    main()

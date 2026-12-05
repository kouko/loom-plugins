def export(text):
    return text.rstrip("\n") + "\n"

if __name__ == "__main__":
    assert export("hello") == "hello\n"
    print("export smoke OK")

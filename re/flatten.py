def flatten(xs):
    out = []
    for x in xs:
        if isinstance(x, (list, tuple)):
            out.extend(flatten(x))
        else:
            out.append(x)
    return out
if __name__ == "__main__":
    inp = [[1,'a',['cat'],2], [[[3]], 'dog'], 4, 5]
    print(flatten(inp))  # [1, 'a', 'cat', 2, 3, 'dog', 4, 5]

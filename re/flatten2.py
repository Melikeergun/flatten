def deep_reverse(x):
    #listeyse: önce içtrekleri ters çevir, sonra kendini ters çevir
    if isinstance(x, (list, tuple)):
        return type(x)(deep_reverse(y) for y in reversed(x))
    else:
        return x

inp =[[1,2], [3,4], [5,6]]
out = deep_reverse(inp)
print(out)  # [[5, 6], [3, 4], [
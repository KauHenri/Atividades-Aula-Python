from math import inf

def supremo(w):
    if len(w) == 0:
        return -inf
    elif len(w) == 1:
        return w[0]
    else:
        max_rest = supremo(w[1:])
        return w[0] if w[0] > max_rest else max_rest

def input_list_int(msg):
    while True:
        inp = input(msg).replace(" ","")
        if inp == "":
            return [] 
        ints = inp.split(",")
        if all(list(c.isnumeric() or (c[1:].isnumeric() and c[0] == "-") for c in ints)):
            list_int = []
            for n in ints:
                list_int.append(int(n))
            return list_int

w = input_list_int("Entre com a lista de números separados por ',': ")
print("")
print("Resultado: ")
print(f"O supremo da lista {w} é {supremo(w)}")

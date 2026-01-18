def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

if __name__ == '__main__':
    print(factorial(5))
    lst = [1, "A", True, 3.5]
    print(lst[2]) #indexing
    print(lst[-2])
    print(lst[:2]) #slicing
    print(lst[1:3])
    print(lst[2:])
    print(lst[::]) #copy
    print(lst[::-1])
    print(lst.index("A"))
    name = "Alaa Shamaseen"
    print(name[:4])

    tpl =(1, "A", True, 3.5)
    print(tpl)
    tpl = tpl + (555, )
    print(tpl)
    tpl = tpl[1:]
    print(tpl)
    tpl = tpl[:2]
    print(tpl)

    tpl = (5, 10 ,15)
    st = "Alaa Shamaseen"
    lst = [5, 10, 15]

    print(st)
    print(lst)
    print(tpl)
    st = st.upper()
    lst.append(20)
    print(st)
    print(lst)
    #packing in tuple
    tpl2 = (5, 10, 15)
    print(tpl2)
    print(type(tpl2))
    a = 10
    b = 15
    c = 150
    tpl3 = (a, b, c)
    print(tpl3)
    print(type(tpl3))

    #unpacking tuple
    x, y , *z = tpl3
    print(x,y ,z)
    print(type(tpl3))
    print(type(z))

    a = 15
    b = 20
    a, b = b, a
    print(a, b)

    #set
    se = set()
    se = {5, 9, 25, 6, 3, 33, 7, 8, 95, 99, 1}
    print(se)
    print(se.pop())
    print(se.remove(6))
    print(se)
    print(sorted(se))
    # print set by for loop
    for x in se:
        print(x, end= " ")
    print()
    #print set by while
    while se:
        print(se.pop(), end= " ")

    dct = {
        5: [5, 10, 99],
        5: 10,
        9:9,
        "age": 25,
        5:15
    }
    print()
    print(dct)
    print(dct[5])
    print(dct["age"])
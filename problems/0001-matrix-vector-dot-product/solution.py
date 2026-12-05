def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    result=[]
    if(len(a[1])!=len(b)):
        return -1
    for val in a :
        total=0
        for i in range(len(b)):
            total+=val[i]*b[i]

        result.append(total)
    return result

    pass
    
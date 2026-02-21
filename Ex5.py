def greatestNumber(array):
    maior = array[0]  # assume o primeiro como maior

    for num in array:
        if num > maior:
            maior = num

    return maior

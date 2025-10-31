def xor(a: str, b: str) -> str:
    """Perform XOR between two binary strings (skip first bit)."""
    result = []
    for i in range(1, len(b)):
        result.append('0' if a[i] == b[i] else '1')
    return ''.join(result)


def mod2div(dividend: str, divisor: str) -> str:
    """Perform Modulo-2 Division and return the remainder."""
    pick = len(divisor)
    tmp = dividend[0:pick]

    while pick < len(dividend):
        if tmp[0] == '1':
            tmp = xor(divisor, tmp) + dividend[pick]
        else:
            tmp = xor('0' * pick, tmp) + dividend[pick]
        pick += 1

    # Final step
    if tmp[0] == '1':
        tmp = xor(divisor, tmp)
    else:
        tmp = xor('0' * pick, tmp)

    return tmp


def encode_data(data: str, key: str) -> str:
    """Encode data using CRC by appending remainder to data."""
    keylen = len(key)
    appended_data = data + '0' * (keylen - 1)
    remainder = mod2div(appended_data, key)
    return data + remainder


def main():
    data = input("Enter message bits: ")
    key = input("Enter generator polynomial: ")

    # Transmitter side
    codeword = encode_data(data, key)
    print("Transmitted Codeword:", codeword)

    # Receiver side
    received = input("Enter received codeword: ")
    remainder = mod2div(received, key)

    if int(remainder) == 0:
        print("No Error: Data received correctly!")
    else:
        print("Error detected in received data!")


if __name__ == "__main__":
    main()

import random

def encode_hamming(data):
        n = len(data)
        p = 0

        # calculate no of parity bits needed
        while (2 ** p) < ( n + p + 1):
                p += 1
        
        encoded = ['0']         # placeholder at index 0, (unused, for 1-based indexing)
        j = 0
        k = n-1

        # insert parity bits as '0' at power-of-two positions
        for i in range(1, n + p + 1):
                if i == 2 ** j:
                        encoded.append('0')
                        j += 1
                else:
                        encoded.append(data[k])
                        k -= 1

        # Calculate parity bits
        for i in range(p):
                parity_index = 2 ** i
                count = 0
                for bit_index in range(parity_index, n + p + 1, parity_index * 2):
                        for l in range(parity_index):
                                if bit_index + l <= n + p:
                                        if encoded[bit_index + l] == '1':
                                                count += 1

                if count % 2 != 0:
                        encoded[parity_index] = '1'
                
        return ''.join(encoded)


def introduce_error(encoded):
        error_position = random.randint(0, len(encoded) - 1)
        received = list(encoded)
        received[error_position] = '1' if received[error_position] == '0' else '0'
        return ''.join(received), error_position

def correct_hamming(received):
        n = len(received) - 1
        p = 0
        parity_error = []

        while (2 ** p) < (n + 1):
                p += 1

        for i in range(p):
                parity_index = 2 ** i
                count = 0
                for bit_index in range(parity_index, n+1, parity_index * 2):
                        for l in range(parity_index):
                                if bit_index + l <= n:
                                        if received[bit_index + l] == '1':
                                                count += 1
                parity_error.insert(0, '1' if count %2 != 0 else '0')

        
        error_position = int(''.join(parity_error), 2)

        if error_position > 0:
                corrected = list(received)
                corrected[error_position] = '1' if corrected[error_position] == '0' else '0'
                print(f"Error was at position {error_position}")
                return ''.join(corrected)
        
        return received

def get_data_bits(encoded):
        data_bits = []
        n = len(encoded)

        for i in range(n-1, 0, -1):
                if (i & (i - 1)) != 0:          # not power of 2
                        data_bits.append(encoded[i])
                
        return ''.join(data_bits)

def get_parity_bits(encoded):
        parity_bits = []
        n = len(encoded)

        for i in range(1, n):
                if (i & (i-1)) == 0:            # power of 2
                        parity_bits.append(encoded[i])

        return ''.join(parity_bits)


def main():
        data = input("\nEnter the data bits (binary string): ")

        encoded = encode_hamming(data)
        print("\nEncoded Hamming Code:")
        print(encoded[::-1])  # reversed for display

        received, pos = introduce_error(encoded)
        print("\nReceived with Error:")
        print(received[::-1])
        print(f"(Error introduced at bit position {pos})")

        print("\nCorrected Hamming Code:")
        corrected = correct_hamming(received)
        print(corrected[::-1])

        print("\nInformation Obtained at the end:")
        print("Data Bits:", get_data_bits(corrected))
        print("Parity Bits:", get_parity_bits(corrected))
        print()


if __name__ == "__main__":
        main()

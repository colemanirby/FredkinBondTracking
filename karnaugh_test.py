

def main():
    
    # bools = [0, 1]
    # print("a,b,c | a', b', c'")
    # for a in bools:
    #     for b in bools:
    #         for c in bools:

    #             a_prime = (a & c) | (a & b) | (b & ~c)
    #             b_prime = (a & ~b) | (a & c) | (b & c)
    #             c_prime = (~a & c) | (b & c) | (a & b)
    #             print(a,b,c, " | ", a_prime, b_prime, c_prime)

    chain = 0b10100110

    N = 5
    i = 1

    shift_amount = N - i

    my_triplet = (chain >> shift_amount) & 0b111

    left_bit = (my_triplet >> 2) & 1
    middle_bit = (my_triplet >> 1) &1
    right_bit = my_triplet & 1

    new_left_bit = 1
    new_middle_bit = 0
    new_right_bit = 0
    new_triplet = (new_left_bit << 2) | (new_middle_bit << 1) | new_right_bit

    mask = ~(0b111 << shift_amount)
    masked_chain = chain & mask
    final_chain = masked_chain | (new_triplet << shift_amount)

    print("my_triplet ", bin(my_triplet))
    print(left_bit)
    print(middle_bit)
    print(right_bit)

    print(bin(mask))
    print(bin(masked_chain))
    print(bin(final_chain))

    # print(bin(my_triplet))

    # left_bit = my_triplet & 0b100
    # middle_bit = my_triplet & 0b010
    # right_bit = my_triplet & 0b001

    

    # new_triplet = 0b110

    # mask = ~(0b111 << 0)
    # masked_chain = chain & mask

    # final_chain = masked_chain | (new_triplet << 1)

    
    # print(bin(chain))
    # print(bin(masked_chain))
    # print(bin(final_chain))
                

if __name__ == "__main__":
    main()
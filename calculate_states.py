import math


def main():
    N = 300
    s = 10
    N_2 = (N/2).__int__()
    numerator = 2 *(s + 1)
    denominator = N
    binomial = math.comb(N, N_2 - s - 1)

    print(numerator*binomial/denominator)

if __name__=="__main__":
    main()
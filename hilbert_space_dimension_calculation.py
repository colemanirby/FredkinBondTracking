import math

def main():
    N = 20

    groundstate_count = calculate_groundstate(N)
    only_mismatch_count = calculate_only_mismatch_states(N)
    spin_sector_count = calculate_spinsector_states(N)
    mismatch_sector_count = calculate_mismatch_sector_states(N)

    print("Dimension of Hilbert Space: ", groundstate_count + only_mismatch_count + spin_sector_count + mismatch_sector_count)
    print("m = 0, s = 0: ",groundstate_count)
    print("m = 0, s > 0 ", spin_sector_count)
    print("m > 0, s = 0 ", only_mismatch_count)
    print("m > 0, s > 0 ", mismatch_sector_count)


def calculate_groundstate(N):
    N_2 = (N/2).__int__()

    binomial = math.comb(N, N_2)

    result = binomial/(N_2 + 1)
    
    return result

def calculate_only_mismatch_states(N):
    N_2 = (N/2).__int__()
    sum = 0
    max_m = N_2 - 2
    for m in range(1, max_m + 1):
        numerator = 2 *(m + 1) + 1
        binomial = math.comb(N - 1, N_2 - m - 2)
        sum+= binomial * numerator / (N - 1)
    return sum



def calculate_spinsector_states(N):
    N_2 = (N/2).__int__()
    max_s_for_size = N_2 - 1
    sum = 0
    for s in range(1, max_s_for_size + 1):
        numerator = 2 * (s + 1)
        binomial = math.comb(N, N_2 - s - 1)
        sum += binomial * numerator / N

    return 2 * sum

def calculate_mismatch_sector_states(N):
    N_2 = (N/2).__int__()
    max_s_for_size = N_2 - 1
    sum = 0
    for s in range(1, max_s_for_size + 1):
        max_m = N_2 - s - 2
        for m in range(1, max_m + 1):
            numerator = 2 *(s + m + 1) + 1
            binomial = math.comb(N - 1, N_2 - s - m - 2)
            sum+= binomial * numerator / (N - 1)
    return 2 * sum
if __name__ == "__main__":
    main()
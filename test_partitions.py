def partition_ns(N_min, N_max, k):
    total_work = 0
    min = N_min
    ranges = []
    base_string = "systemd-inhibit python3 simulate_mismatches.py + *"
    for N in range(N_min, N_max +1, 2):
        total_work += N**4
        if total_work >= 32400000000:
            total_work = 0
            command_string = base_string.replace("+", min.__str__())
            final_string = command_string.replace("*", N.__str__())
            # ranges.append(final_string)
            print(final_string)
            min = N + 2


    print(ranges)
    


def main():
    
    print(partition_ns(6, 300, 10))
    print(8100000000 * 2.5)

if __name__ == "__main__":
    main()
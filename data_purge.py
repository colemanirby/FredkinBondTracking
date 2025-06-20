import os
import pandas as pd
import math

def main():
    size_GB = 2000000000
    # size_bytes = os.path.getsize("C:/Users/ckirb/OneDrive/Desktop/School/Python/Data/N128/Mismatches/s0/spin_info/m1_spin_info.csv")
    # df = pd.read_csv("C:/Users/ckirb/OneDrive/Desktop/School/Python/Data/N128/Mismatches/s0/spin_info/m1_spin_info.csv")
    # total_rows = len(df)
    # new_rows = math.floor(total_rows/2)
    # df = pd.read_csv("C:/Users/ckirb/OneDrive/Desktop/School/Python/Data/N128/Mismatches/s0/spin_info/m1_spin_info.csv", nrows = new_rows)
    # df.to_csv("C:/Users/ckirb/OneDrive/Desktop/School/Python/Data/N128/Mismatches/s0/spin_info/m1_spin_info_copy.csv")

    # print(size_bytes)

    for N in range(6, 137, 2):
        max_s_for_size = (N/2 - 1).__int__()
        for s in range(0, max_s_for_size + 1):
            max_m = (N/2 - 2 - s).__int__()
            for m in range(1, max_m + 1):
                filename = "C:/Users/ckirb/OneDrive/Desktop/School/Python/Data/N"+N.__str__()+"/Mismatches/s"+s.__str__()+"/spin_info/m"+m.__str__()+"_spin_info.csv"
                file_size = os.path.getsize(filename)
                if file_size > size_GB:
                    print("file", filename, "has size, ",file_size)
                    df = pd.read_csv(filename)
                    total_rows = len(df)
                    new_rows = math.floor(total_rows/2)
                    df = pd.read_csv(filename, nrows = new_rows)
                    df.to_csv(filename)



if __name__ == "__main__":
    main()
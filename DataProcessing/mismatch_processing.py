import pandas as pd
import sys


def main():
    meta_df = pd.DataFrame()
    for N in range(6, 301, 2):
        max_sector_for_size = (N/2 - 1).__int__()
        for s in range(0, max_sector_for_size):
            max_m = (N/2 - 2 - s).__int__()
            m_array = []
            N_array = []
            s_array = []
            mean_array = []
            std_array = []
            err_array = []
            for m in range(1, max_m + 1):
                N_array.append(N)
                s_array.append(s)
                m_array.append(m)
                file_name = "C:/Users/ckirb/OneDrive/Desktop/School/MismatchData/Data/N"+N.__str__()+"/Mismatches/s"+s.__str__()+"/lifetimes/m"+m.__str__()+"_lifetimes.csv"
                data = pd.read_csv(file_name)['lifetimes']
                mean = data.mean()
                mean_array.append(mean)
                sd = data.std()
                std_array.append(sd)
                err = data.sem()
                err_array.append(err)
            temp_df = pd.DataFrame({'chain_size': N_array, 'ss': s_array, 'm': m_array, 'mean': mean_array, 'dev': std_array, 'err': err_array})
            temp_df[["chain_size", "ss", "m"]] = temp_df[["chain_size", "ss", "m"]].astype(int)
            meta_df = pd.concat([meta_df, temp_df])
        print("completed N: ", N)
    meta_df.to_csv('processed_m_data.csv', sep = ' ', index = False)
                
if __name__ == "__main__":
    main()
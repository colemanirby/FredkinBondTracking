import pandas as pd
import os
import numpy as np
import math
import matplotlib.pyplot as plt

def main():
    N = 128
    sqrtN = math.floor(math.sqrt(N))
    s = 5
    min_m = 1
    max_m = (N/2 - 2 - s).__int__()

    mean_lifetimes = []
    std_lifetimes = []
    std_err_lifetimes = []
    variance_lifetimes = []
    m_array = []
    os.makedirs("Plots/N"+N.__str__()+"/Lifetimes/", exist_ok = True)
    for m in range(min_m, max_m + 1):

        m_array.append(m)

        data_filename = "Data/N"+N.__str__()+"/Mismatches/s"+s.__str__()+"/lifetimes/m"+ m.__str__()+"_lifetimes.csv"

        df = pd.read_csv(data_filename)
        mean_lifetime = df["lifetimes"].mean()
        std_lifetime = df["lifetimes"].std()
        variance_lifetime = df["lifetimes"].var()
        std_err = df["lifetimes"].std(ddof=1) / np.sqrt(len(df["lifetimes"]))
        mean_lifetimes.append(mean_lifetime)
        std_lifetimes.append(std_lifetime)
        std_err_lifetimes.append(std_err)
        variance_lifetimes.append(variance_lifetime)

    figure_name = "Plots/N"+N.__str__()+"/Lifetimes/s_"+s.__str__()+"_lifetimes.jpg"

    plotting_df = pd.DataFrame({"m": m_array, "mean": mean_lifetimes, "std": std_lifetimes, "var": variance_lifetimes, "err": std_err_lifetimes} )

    plt.axvline(x=sqrtN, color='black', linestyle='--', linewidth=2, label='m = sqrt(N)')

    plt.errorbar(plotting_df["m"], plotting_df["mean"], yerr=plotting_df["err"], fmt='o', ecolor='black', capsize=6, linestyle='none')

    plt.xlabel('m')
    plt.ylabel(r'$\tau$')
    plt.title(r'$\tau$ vs m, N = ' + N.__str__()+" s = " + s.__str__())
    plt.legend()
    plt.grid(True)
    # plt.show()
    
    plt.savefig(figure_name, dpi = 600)
    plt.close()

if __name__ == "__main__":
    main()
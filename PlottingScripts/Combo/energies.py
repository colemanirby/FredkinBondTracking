import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator
from matplotlib.ticker import ScalarFormatter, LogLocator

def main():
    print("main")
    max_s = 6
    max_m = 6
    N = 300
    numerator = N/2 - 1
    df_m = pd.read_csv("processed_m_data.csv", sep = ' ')
    df_s = pd.read_csv("per_N_pivot.csv", sep = '\t')
    df_m_300 = df_m[df_m['chain_size'] == N]
    df_m_300['E'] = numerator/(df_m_300['mean'] + 1)
    df_s_300 = df_s[df_s['chain_size'] == N]
    df_s_300['E'] = numerator/(df_s_300['mean'] + 1)
    df_m_only = df_m_300[df_m_300['ss'] == 0]
    df_m_only['E'] = numerator/(df_m_only['mean'] + 1)

    df_s_300_lim = df_s_300[df_s_300['ss'] <= max_s]
    plt.scatter(df_s_300_lim['ss'], df_s_300_lim['E'], color= 'black', label = "m = 0")
    df_m_only_lim = df_m_only[df_m_only['m'] <= max_m]
    # plt.scatter(0, df_m_only_lim['E'])
    # plt.show()
    number_of_colors = max_m + 1
    colors = [plt.cm.turbo(i) for i in np.linspace(0,1,number_of_colors, endpoint=False)]
    add_labels = True

    for m in range(0, max_m + 1):
        data_point = df_m_only[df_m_only['m'] == m]
        plt.scatter(data_point['ss'], data_point['E'], color = colors[m])

    for s in range(1, max_s + 1):
        max_m_for_size = 148 - s
        temp_df = pd.DataFrame()
        mean_m = []
        # s = []
        if s>1:
            add_labels = False
        for m in range(1, max_m + 1):
            df_for_m = df_m_300[df_m_300['m'] == m]
            df_for_m_s = df_for_m[df_for_m['ss'] == s]
            # print(df_for_m)
            # print(df_for_m_s)
            if add_labels:
                plt.scatter(df_for_m_s['ss'], df_for_m_s['E'], color = colors[m], label = "m = "+m.__str__())
            else:
                plt.scatter(df_for_m_s['ss'], df_for_m_s['E'], color = colors[m])
    ax = plt.gca()
    plt.grid(True)
    plt.title(r"Energy spectrum for $N = "+N.__str__()+r"$ and $m \leq "+m.__str__()+r"$" )
    plt.yscale("log")
    plt.legend()
    plt.xlabel("s")
    plt.ylabel("E")
    plt.tight_layout()
    ax.xaxis.set_major_locator(MultipleLocator(1))
    plt.savefig("Plots/Mismatches/trying_to_find_E.jpg", dpi = 600)
            






    




if __name__ == "__main__":
    main()
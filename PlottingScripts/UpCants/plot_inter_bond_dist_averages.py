import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import math
import os

def main():
    N = 128
    sqrtN = math.floor(math.sqrt(N))
    min_sector = 1
    max_sector = 30
    max_sector_for_size = ((N/2) - 1).__int__()
    os.makedirs("Plots/N"+N.__str__()+"/Averages/UpCants/", exist_ok = True)
    
    bond_names = ["u2mu1m1"]
    for bond_name in bond_names:
        spin_sectors = []
        mean_collection = []
        variance_collection = []
        errors = []
        for s in range(min_sector, max_sector_for_size + 1):
            filename = "Data/N"+N.__str__()+"/data_N"+N.__str__()+"_s"+s.__str__()+".csv"
            df = pd.read_csv(filename)
            spin_sectors.append(s)
            df_vals = df[bond_name]
            mean = df_vals.mean()
            variance = df_vals.var()
            standard_error = df_vals.std(ddof=1) / np.sqrt(len(df_vals))
            errors.append(standard_error)
            mean_collection.append(mean)
            variance_collection.append(variance)
    
        figure_name = "Plots/N"+N.__str__()+"/Averages/UpCants/"+bond_name+"_means.jpg"
        plotting_df = pd.DataFrame({"sectors": spin_sectors, "means": mean_collection, "variances": variance_collection, "errors": errors })

        plt.axvline(x=sqrtN, color='black', linestyle='--', linewidth=2, label='s = sqrt(N)')

        plt.errorbar(plotting_df["sectors"], plotting_df["means"], yerr=plotting_df["errors"], fmt='o', ecolor='black', capsize=6, linestyle='none')
        
        plt.xlabel('s')
        plt.ylabel('<'+bond_name+'>')
        plt.title('Mean vs s, N = ' + N.__str__())
        plt.legend()
        plt.grid(True)
        plt.savefig(figure_name, dpi = 600)
        # plt.show()
        plt.close()

        figure_name = "Plots/N"+N.__str__()+"/Averages/UpCants/"+bond_name+"_variances.jpg"
        plt.axvline(x=sqrtN, color='black', linestyle='--', linewidth=2, label='s = sqrt(N)')
        plt.errorbar(plotting_df["sectors"], plotting_df["variances"], yerr = plotting_df["errors"], fmt='o', ecolor='black', capsize=6, linestyle='none')
        plt.xlabel('s')
        plt.ylabel('Var('+bond_name+')')
        plt.title('Variance vs S, N = ' + N.__str__())
        plt.legend()
        plt.grid(True)
        plt.savefig(figure_name, dpi = 600)
        # plt.show()
        plt.close()

    spin_names = ["u1_index", "u2_index"]
    for spin_name in spin_names:
        spin_sectors = []
        mean_collection = []
        variance_collection = []
        errors = []
        for s in range(min_sector, max_sector_for_size + 1):
            filename = "Data/N"+N.__str__()+"/data_N"+N.__str__()+"_s"+s.__str__()+".csv"
            df = pd.read_csv(filename)
            spin_sectors.append(s)
            df = df[spin_name]
            standard_error = df.std(ddof=1) / np.sqrt(len(df))
            errors.append(standard_error)
            mean = df.mean()
            variance = df.var()
            mean_collection.append(mean)
            variance_collection.append(variance)
        plotting_df = pd.DataFrame({"sectors": spin_sectors, "means": mean_collection, "variances": variance_collection, "errors": errors })
        figure_name = "Plots/N"+N.__str__()+"/Averages/UpCants/"+spin_name+"_position_means.jpg"
        plt.axvline(x=sqrtN, color='black', linestyle='--', linewidth=2, label='s = sqrt(N)')

        plt.errorbar(plotting_df["sectors"], plotting_df["means"], yerr=plotting_df["errors"], fmt='o', ecolor='black', capsize=6, linestyle='none')
        plt.xlabel('s')
        plt.ylabel('<'+spin_name+'>')
        plt.title('Mean Position vs s, N = '+N.__str__())
        plt.legend()
        plt.grid(True)
        plt.savefig(figure_name, dpi = 600)
        # plt.show()
        plt.close()

        plt.axvline(x=sqrtN, color='black', linestyle='--', linewidth=2, label='s = sqrt(N)')
        plt.errorbar(plotting_df["sectors"], plotting_df["variances"], yerr=plotting_df["errors"], fmt='o', ecolor='black', capsize=6, linestyle='none')
        plt.xlabel('s')
        plt.ylabel('Var('+spin_name+')')
        plt.title('Variance in Position vs s, N = '+N.__str__())
        plt.grid(True)
        figure_name = "Plots/N"+N.__str__()+"/Averages/UpCants/"+spin_name+"_position_variances.jpg"
       
        plt.legend()
        plt.savefig(figure_name, dpi = 600)
        # plt.show()
        plt.close()
    

        

if __name__ == "__main__":
    main()
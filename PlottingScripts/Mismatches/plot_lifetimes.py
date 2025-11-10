import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def main():
    print("main")
    df = pd.read_csv("processed_m_data.csv", sep = ' ')
    df_m_only = df[df['ss'] == 0]

    df_N_300 = df_m_only[df_m_only['chain_size'] == 300]
    df_N_300 = df_N_300[df_N_300['m'] <= 17]
    df_N_300['logerr'] = df_N_300['err']/(df_N_300['mean']*np.log(10))
    # plt.scatter(df_N_300["m"], df_N_300["mean"])
    plt.errorbar(df_N_300["m"], np.log10(df_N_300["mean"]), yerr=df_N_300['logerr'], fmt='o', capsize=5)
    plt.title("Mean Lifetime for N = 300 and s = 0")
    plt.xlabel("m")
    plt.ylabel(r"$\log{\tau}$")
    # plt.show()
    # plt.axvline(x=17, color='black', linestyle='--', linewidth=2, label=r'm = $\sqrt{N}$')
    plt.legend()
    plt.grid(True)
    plt.savefig("Plots/Mismatches/logtau_vs_m_N300_s0.jpg", dpi = 600)
    plt.close()

    df_upcants = pd.read_csv("per_N_pivot.csv", sep = '\t')
    df_N_300 = df_upcants[df_upcants["chain_size"] == 300]
    df_N_300 = df_N_300[df_N_300["ss"] <= 17]
    df_N_300['logmean'] = np.log10(df_N_300['mean'])
    df_N_300['logerr'] = df_N_300['err']/(df_N_300['mean']*np.log(10))
    plt.errorbar(df_N_300["ss"], np.log10(df_N_300["mean"]), yerr=df_N_300['logerr'], fmt='o', capsize=5)
    plt.title("Mean Lifetime for N = 300 and m = 0")
    plt.xlabel("s")
    plt.ylabel(r"$\log{\tau}$")
    # plt.show()
    # plt.axvline(x=17, color='black', linestyle='--', linewidth=2, label=r's = $\sqrt{N}$')
    plt.legend()
    plt.grid(True)
    plt.savefig("Plots/Mismatches/logtau_vs_s_N300_m0.jpg", dpi = 600)
    plt.close()

    plt.errorbar(np.log10(df_N_300["ss"]), np.log10(df_N_300["mean"]), yerr=df_N_300['logerr'], fmt='o', capsize=5)
    plt.title("Mean Lifetime for N = 300 and m = 0")
    plt.xlabel(r"\log{s}")
    plt.ylabel(r"$\log{\tau}$")
    # plt.show()
    plt.axvline(x=1.2, color='black', linestyle='--', linewidth=2, label=r's = $\sqrt{N}$')
    plt.legend()
    plt.grid(True)
    plt.savefig("Plots/Mismatches/logtau_vs_logs_N300_m0.jpg", dpi = 600)
    plt.close()

    df_N_300 = df_m_only[df_m_only['chain_size'] == 300]
    df_N_300['logmean'] = np.log10(df_N_300['mean'])
    df_N_300['logerr'] = df_N_300['err']/(df_N_300['mean']*np.log(10))
    plt.errorbar(np.log10(df_N_300["m"]), np.log10(df_N_300["mean"]), yerr=df_N_300['logerr'], fmt='o', capsize=5)
    plt.title("Mean Lifetime for N = 300 and s = 0 with mismatches")
    plt.xlabel(r"$\log{m}$")
    plt.ylabel(r"$\log{\tau}$")
    # plt.show()
    plt.axvline(x=1.2, color='black', linestyle='--', linewidth=2, label=r'm = $\log{\sqrt{N}}$')
    plt.legend()
    plt.grid(True)
    plt.savefig("Plots/Mismatches/logtau_vs_logm_N300_s0.jpg", dpi = 600)
    plt.close()

    plt.errorbar(df_N_300["m"], df_N_300["mean"], yerr=df_N_300['err'], fmt='o', capsize=5)
    plt.title("Mean Lifetime for N = 300 and s = 0 with mismatches")
    plt.xlabel("m")
    plt.ylabel(r"$\tau$")
    # plt.show()
    plt.axvline(x=17, color='black', linestyle='--', linewidth=2, label=r'm = $\sqrt{N}$')
    plt.legend()
    plt.grid(True)
    plt.savefig("Plots/Mismatches/tau_vs_m_N300_s0.jpg", dpi = 600)
    plt.close()

    # df_N_300["E"] = 149/(df_N_300["mean"] + 1)

    # plt.scatter(df_N_300["m"], df_N_300["E"])
    # plt.title("Mean Energy for N = 300 and s = 0 with mismatches")
    # plt.xlabel("m")
    # plt.ylabel(r"E")
    # # plt.show()
    # plt.axvline(x=17, color='black', linestyle='--', linewidth=2, label=r'm = $\sqrt{N}$')
    # plt.legend()
    # plt.grid(True)
    # plt.savefig("Plots/Mismatches/E_vs_m_N300_s0.jpg", dpi = 600)
    # plt.close()

    # df_N_300["logE"] = np.log10((149/(df_N_300["mean"] + 1)*(300**3.18)))
    # # df_N_300 = df_N_300[df_N_300["m"] <= 30]
    # plt.scatter(df_N_300["m"], df_N_300["logE"])
    # plt.title("Mean Energy for N = 300 and s = 0 with mismatches")
    # plt.xlabel("m")
    # plt.ylabel(r"$\log{EN^z}$")
    # # plt.show()
    # plt.axvline(x=17, color='black', linestyle='--', linewidth=2, label=r'm = $\sqrt{N}$')
    # plt.legend()
    # plt.grid(True)
    # plt.savefig("Plots/Mismatches/logscaledE_vs_m_N300_s0.jpg", dpi = 600)
    # plt.close()

    # df_upcants = pd.read_csv("per_N_pivot.csv", sep = '\t')

    # df_upcants_N_300 = df_upcants[df_upcants['chain_size'] == 300]

    # df_mismatch_N_300 = df_m_only[df_m_only['chain_size'] == 300]

    # # Error Propogation is approximately sigma_e = |de/dx| * sigma_x
    # df_upcants_N_300['E'] = 149/(df_upcants_N_300['mean']+1)
    # df_upcants_N_300['E_err'] = df_upcants_N_300['err'] * 149 / ((df_upcants_N_300['mean']+1)**2)
    # df_mismatch_N_300['E'] = 149/(df_mismatch_N_300['mean']+1)
    # df_mismatch_N_300['E_err'] = 149 * df_mismatch_N_300['err']/((df_mismatch_N_300['mean'] + 1)**2)

    # plt.errorbar(df_upcants_N_300["ss"],df_upcants_N_300["E"], yerr=df_upcants_N_300['E_err'], fmt='o', markersize = 2, capsize=3, color = "blue", label = r'E(s)')
    # plt.errorbar(df_mismatch_N_300["m"],df_mismatch_N_300["E"], yerr=df_mismatch_N_300['E_err'], fmt='o', markersize = 2, capsize=3, color = "red", label = r'E(m)')
    # plt.title("Energies for m > 0 s = 0 and s > 0 m = 0")
    # plt.xlabel(r'm,s')
    # plt.ylabel(r'E')
    # plt.legend()
    # plt.grid(True)
    # plt.savefig("Plots/Mismatches/E_vs_m_and_s_comp.jpg", dpi = 600)
    # # plt.show()
    # plt.close()

    df_N_300 = df[df['chain_size'] == 300]
    m_lim = 15
    s_lim = 15
    df_N_300 = df_N_300[df_N_300['ss'] <= s_lim]
    df_N_300['logmean'] = np.log10(df_N_300['mean'])
    df_N_300['logerr'] = df_N_300['err']/(df_N_300['mean']*np.log(10))
    number_of_colors = 16
    colors = [plt.cm.turbo(i) for i in np.linspace(0,1,number_of_colors, endpoint=False)]
    color_index = 0
    for ss_val, group in df_N_300.groupby('ss'):
        plt.errorbar(group['m'], group['logmean'], yerr=group['logerr'], fmt = 'o', capsize=5, label=f'ss = {ss_val}', color = colors[color_index])
        color_index+=1
        # plt.plot(group['m'], group['logmean'] )
    plt.xlabel('m')
    plt.ylabel(r'$\log{\tau}$')
    plt.legend()
    plt.title('Mean lifetime vs m for each ss')
    plt.savefig("Plots/Mismatches/logtau_vs_m_and_s.jpg", dpi = 600)
    plt.close()



    df_N_300 = df[df['chain_size'] == 300]
    m_lim = 15
    s_lim = 15
    df_N_300 = df_N_300[df_N_300['ss'] <= s_lim]
    df_N_300['logmean'] = np.log10(df_N_300['mean'])
    df_N_300['logm'] = np.log10(df_N_300['m'])
    df_N_300['logerr'] = df_N_300['err']/(df_N_300['mean']*np.log(10))
    number_of_colors = 16
    colors = [plt.cm.turbo(i) for i in np.linspace(0,1,number_of_colors, endpoint=False)]
    color_index = 0
    for ss_val, group in df_N_300.groupby('ss'):
        plt.errorbar(group['logm'], group['logmean'], yerr=group['logerr'], fmt = 'o', capsize=5, label=f'ss = {ss_val}', color = colors[color_index])
        color_index+=1
        # plt.plot(group['m'], group['logmean'] )
    plt.xlabel(r'$\log{m}$')
    plt.ylabel(r'$\log{\tau}$')
    plt.legend()
    plt.tight_layout()
    plt.title('Mean lifetime vs m for each ss')
    plt.savefig("Plots/Mismatches/logtau_vs_logm_and_s.jpg", dpi = 600)
    plt.close()




    




if __name__ == "__main__":
    main()
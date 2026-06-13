import pandas as pd
from SmartContract.scripts.metrics import *
import matplotlib.pyplot as plt
from termcolor import colored, cprint


def Analysis_DT():

    COM_A = np.load(f'Analysis\\DT_Analysis\\COM_A.npy')
    COM_B = np.load(f'Analysis\\DT_Analysis\\COM_B.npy')
    COM_C = np.load(f'Analysis\\DT_Analysis\\COM_C.npy')
    COM_D = np.load(f'Analysis\\DT_Analysis\\COM_D.npy')
    COM_E = np.load(f'Analysis\\DT_Analysis\\COM_E.npy')
    COM_F = np.load(f'Analysis\\DT_Analysis\\COM_F.npy')

    AA = COM_A.transpose()
    BB = COM_B.transpose()
    CC = COM_C.transpose()
    DD = COM_D.transpose()
    EE = COM_E.transpose()
    FF = COM_F.transpose()

    gen_user = np.column_stack((AA[0], BB[0], CC[0], DD[0], EE[0], FF[0]))
    tran_time = np.column_stack((AA[1], BB[1], CC[1], DD[1], EE[1], FF[1]))
    res = np.column_stack((AA[2], BB[2], CC[2], DD[2], EE[2], FF[2]))
    agg_time = np.column_stack((AA[3], BB[3], CC[3], DD[3], EE[3], FF[3]))
    mem = np.column_stack((AA[4], BB[4], CC[4], DD[4], EE[4], FF[4]))

    return gen_user, tran_time, res, agg_time, mem


def Analysis_RT():

    COM_A = np.load(f'Analysis\\RT_Analysis\\COM_A.npy')
    COM_B = np.load(f'Analysis\\RT_Analysis\\COM_B.npy')
    COM_C = np.load(f'Analysis\\RT_Analysis\\COM_C.npy')
    COM_D = np.load(f'Analysis\\RT_Analysis\\COM_D.npy')
    COM_E = np.load(f'Analysis\\RT_Analysis\\COM_E.npy')
    COM_F = np.load(f'Analysis\\RT_Analysis\\COM_F.npy')

    AA = COM_A.transpose()
    BB = COM_B.transpose()
    CC = COM_C.transpose()
    DD = COM_D.transpose()
    EE = COM_E.transpose()
    FF = COM_F.transpose()

    gen_user = np.column_stack((AA[0], BB[0], CC[0], DD[0], EE[0], FF[0]))
    tran_time = np.column_stack((AA[1], BB[1], CC[1], DD[1], EE[1], FF[1]))
    res = np.column_stack((AA[2], BB[2], CC[2], DD[2], EE[2], FF[2]))
    agg_time = np.column_stack((AA[3], BB[3], CC[3], DD[3], EE[3], FF[3]))
    mem = np.column_stack((AA[4], BB[4], CC[4], DD[4], EE[4], FF[4]))

    return gen_user, tran_time, res, agg_time, mem


def statistical_val(data):
    sta_val = []
    for i in range(len(data)):
        val = [np.mean(data[i]), np.var(data[i]), np.max(data[i])]

        sta_val.append(val)

    return np.array(sta_val)


def Complete_Figure_1(perf, str_1, xlab, ylab, clr, plot=True):
    cprint(f"Bar Plot for {ylab.split(' (')[0]}", color='grey',
           on_color='on_cyan')
    cprint("========================= ", color='magenta')

    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str_1
    df.columns = ['50', '100', '150', '200', '250']

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\User_Analysis\\Bar\\{filename}_Graph.csv')
    print(colored('Data transfer Analysis Graph values of' + filename +  'saved as CSV ', 'yellow'))
    # -------------------------------BAR_PLOT-------------------------------------- #
    n_groups = 5
    index = np.arange(n_groups)
    bar_width = 0.10
    opacity = 0.8

    plt.figure(figsize=(10, 8))

    for i in range(len(perf)):
        plt.bar(index + i * bar_width, perf[i][:], bar_width, alpha=opacity, edgecolor='black', color=clr[i],
                label=str_1[i][:])

    plt.xlabel(xlab, weight='bold', fontsize='15')
    plt.ylabel(ylab, weight='bold', fontsize='15')
    plt.xticks(index + bar_width, ('50', '100', '150', '200', '250'), weight='bold', fontsize='14')
    plt.yticks(weight='bold', fontsize='14')
    legend_properties = {'weight': "bold", 'size': '15'}
    plt.legend(loc='lower left', prop=legend_properties)

    plt.savefig(f'Results\\User_Analysis\\Bar\\{filename}_Graph.png', dpi=800)
    print(colored('Data transfer Analysis Graph Image of' + filename + 'saved as CSV ', 'green'))
    if plot:
        plt.show()
        plt.clf()
    plt.close()


def Complete_Figure(perf, str, xlab, ylab, clr, plot=True):

    cprint(f"Line Plot for {ylab.split(' (')[0]}", color='grey',
           on_color='on_white')
    cprint("========================= ", color='magenta')

    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str
    df.columns = ['50', '100', '150', '200', '250']

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\User_Analysis\\Line\\{filename}_Graph.csv')
    print(colored('Comp_Analysis Graph values of ' + filename + f' saved as CSV ', 'yellow'))

    plt.figure(figsize=(10, 8))

    x = ['50', '100', '150', '200', '250']

    perf = perf.T
    for i in range(perf.shape[1]):
        plt.plot(x, perf[:, i], clr[i], label=str[i][:], marker='.', markerfacecolor='k', markersize=5)

    plt.xlabel(xlab, weight='bold', fontsize='15')
    plt.ylabel(ylab, weight='bold', fontsize='15')
    plt.xticks(range(len(x)), ('50', '100', '150', '200', '250'), weight='bold', fontsize='14')
    plt.yticks( weight='bold', fontsize='14')

    legend_properties = {'weight': "bold", 'size': '15'}
    plt.legend(loc='lower center', prop=legend_properties)
    plt.savefig(f'Results\\User_Analysis\\Line\\{filename}_Graph.png', dpi=800)
    print(colored('Perf_Analysis Graph Image of ' + filename + f' saved as PNG ', 'green'))
    if plot:
        plt.show()
        plt.clf()
    plt.close()


def Statistical_DT(perf1, str_1, ylab):

    perf = statistical_val(perf1)
    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str_1
    df.columns = ["Mean", "Variance", "Maximum"]

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\User_Analysis\\Statistical\\{filename}_Graph.csv')
    print(colored('Statistical values of ' + filename + f' saved as CSV ', 'yellow'))
    cprint("=========================================================== ", color='green')


def ComAnalysis_Graph_DT():

    str = ['ECDSA', 'HFSHE', 'Zero-trust authentication', 'EBIAS', 'BSHAHA', 'PQFMAu']
    clr = ["#857f83","#143642","#0f8b8d","#7e935b","#ec9a29","#a8201a"]

    Gen_user, Tran_time, Res, Agg_time, Mem = Analysis_DT()

    xlab = 'Number Of Users'
    ylab = "Genuine User Rate"
    Gen_user = render_DT(Gen_user)
    Complete_Figure_1(Gen_user, str, xlab, ylab, clr)
    Complete_Figure(Gen_user, str, xlab, ylab, clr)
    Statistical_DT(Gen_user, str, ylab)

    ylab = "False User Rate"
    False_user = 1 - Gen_user
    Complete_Figure_1(False_user, str, xlab, ylab, clr)
    Complete_Figure(False_user, str, xlab, ylab, clr)
    Statistical_DT(False_user, str, ylab)

    ylab = "Transaction Time (s)"
    Tran_time[Tran_time == np.max(Tran_time)] = 10
    Tran_time = render1_DT(Tran_time)
    Complete_Figure_1(Tran_time, str, xlab, ylab, clr)
    Complete_Figure(Tran_time, str, xlab, ylab, clr)
    Statistical_DT(Tran_time, str, ylab)

    ylab = "Responsiveness (s)"
    Res = render1_DT(Res)
    Complete_Figure_1(Res, str, xlab, ylab, clr)
    Complete_Figure(Res, str, xlab, ylab, clr)
    Statistical_DT(Res, str, ylab)

    ylab = "Aggregation Time (s)"
    Agg_time = render1_DT(Agg_time)
    Complete_Figure_1(Agg_time, str, xlab, ylab, clr)
    Complete_Figure(Agg_time, str, xlab, ylab, clr)
    Statistical_DT(Agg_time, str, ylab)

    ylab = "Memory Usage (KB)"
    Mem = render1_DT(Mem)
    Complete_Figure_1(Mem, str, xlab, ylab, clr)
    Complete_Figure(Mem, str, xlab, ylab, clr)
    Statistical_DT(Mem, str, ylab)


def Complete_Figure_1_trans(perf, str_1, xlab, ylab, clr, plot=True):

    cprint(f"Bar Plot for {ylab.split(' (')[0]}", color='grey',
           on_color='on_cyan')
    cprint("========================= ", color='magenta')

    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str_1
    df.columns = ['20', '40', '60', '80', '100']

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\Transaction_Analysis\\Bar\\{filename}_Graph.csv')
    print(colored('Data transfer Analysis Graph values of ' + filename + ' saved as CSV ', 'yellow'))
    # -------------------------------BAR_PLOT-------------------------------------- #
    n_groups = 5
    index = np.arange(n_groups)
    bar_width = 0.10
    opacity = 0.8

    plt.figure(figsize=(10, 8))

    for i in range(len(perf)):
        plt.bar(index + i * bar_width, perf[i][:], bar_width, alpha=opacity, edgecolor='black', color=clr[i],
                label=str_1[i][:])

    plt.xlabel(xlab, weight='bold', fontsize='15')
    plt.ylabel(ylab, weight='bold', fontsize='15')
    plt.xticks(index + bar_width, ('20', '40', '60', '80', '100'), weight='bold', fontsize='14')
    plt.yticks(weight='bold', fontsize='14')
    legend_properties = {'weight': "bold", 'size': '15'}
    if filename == "Encryption Time":
        plt.legend(loc='upper left', prop=legend_properties)
    elif filename == "False User Rate":
        plt.legend(loc='upper left', prop=legend_properties)
    else:
        plt.legend(loc='lower left', prop=legend_properties)

    plt.savefig(f'Results\\Transaction_Analysis\\Bar\\{filename}_Graph.png', dpi=800)
    print(colored('Data transfer Analysis Graph Image of ' + filename + ' saved as PNG ', 'green'))
    if plot:
        plt.show()
        plt.clf()
    plt.close()


def Complete_Figure_trans(perf, str, xlab, ylab, clr, plot=True):

    cprint(f"Line Plot for {ylab.split(' (')[0]}", color='grey',
           on_color='on_white')
    cprint("========================= ", color='magenta')

    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str
    df.columns = ['20', '40', '60', '80', '100']

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\Transaction_Analysis\\Line\\{filename}_Graph.csv')
    print(colored('Comp_Analysis Graph values of ' + filename + f' saved as CSV ', 'yellow'))

    plt.figure(figsize=(10, 8))

    x = ['20', '40', '60', '80', '100']

    perf = perf.T
    for i in range(perf.shape[1]):
        plt.plot(x, perf[:, i], clr[i], label=str[i][:], marker='.', markerfacecolor='k', markersize=5)

    plt.xlabel(xlab, weight='bold', fontsize='15')
    plt.ylabel(ylab, weight='bold', fontsize='15')
    plt.xticks(range(len(x)), ('20', '40', '60', '80', '100'), weight='bold', fontsize='14')
    plt.yticks( weight='bold', fontsize='14')

    legend_properties = {'weight': "bold", 'size': '15'}
    plt.legend(loc='lower center', prop=legend_properties)
    plt.savefig(f'Results\\Transaction_Analysis\\Line\\{filename}_Graph.png', dpi=800)
    print(colored('Perf_Analysis Graph Image of ' + filename + f' saved as PNG ', 'green'))
    if plot:
        plt.show()
        plt.clf()
    plt.close()


def Statistical_trans(perf1, str_1, ylab):

    perf = statistical_val(perf1)
    filename = ylab.split(' (')[0]
    df = pd.DataFrame(perf)
    df.index = str_1
    df.columns = ["Mean", "Variance", "Maximum"]

    # --------------------------------SAVE_CSV------------------------------------- #
    df.to_csv(f'Results\\Transaction_Analysis\\Statistical\\{filename}_Graph.csv')
    print(colored('Statistical values of ' + filename + f' saved as CSV ', 'yellow'))
    cprint("=========================================================== ", color='green')


def ComAnalysis_Graph_trans():

    str =['ECDSA', 'HFSHE', 'Zero-trust authentication', 'EBIAS', 'BSHAHA', 'PQFMAu']
    clr = ["#857f83","#143642","#0f8b8d","#7e935b","#ec9a29","#a8201a"]

    Gen_user, Tran_time, Res, Agg_time, Mem = Analysis_RT()

    xlab = 'Number Of Transactions'
    ylab = "Genuine User Rate"
    Gen_user = render_DT(Gen_user)
    Complete_Figure_1_trans(Gen_user, str, xlab, ylab, clr)
    Complete_Figure_trans(Gen_user, str, xlab, ylab, clr)
    Statistical_trans(Gen_user, str, ylab)

    ylab = "False User Rate"
    False_user = 1 - Gen_user
    Complete_Figure_1_trans(False_user, str, xlab, ylab, clr)
    Complete_Figure_trans(False_user, str, xlab, ylab, clr)
    Statistical_trans(False_user, str, ylab)

    ylab = "Transaction Time (s)"
    Tran_time[Tran_time == np.max(Tran_time)] = 10
    Tran_time = render1_DT(Tran_time)
    Complete_Figure_1_trans(Tran_time, str, xlab, ylab, clr)
    Complete_Figure_trans(Tran_time, str, xlab, ylab, clr)
    Statistical_trans(Tran_time, str, ylab)

    ylab = "Responsiveness (s)"
    Res = render1_DT(Res)
    Complete_Figure_1_trans(Res, str, xlab, ylab, clr)
    Complete_Figure_trans(Res, str, xlab, ylab, clr)
    Statistical_trans(Res, str, ylab)

    ylab = "Aggregation Time (s)"
    Agg_time = render1_DT(Agg_time)
    Complete_Figure_1_trans(Agg_time, str, xlab, ylab, clr)
    Complete_Figure_trans(Agg_time, str, xlab, ylab, clr)
    Statistical_trans(Agg_time, str, ylab)

    ylab = "Memory Usage (KB)"
    Mem = render1_DT(Mem)
    Complete_Figure_1_trans(Mem, str, xlab, ylab, clr)
    Complete_Figure_trans(Mem, str, xlab, ylab, clr)
    Statistical_trans(Mem, str, ylab)


def AnalysisResults():
    cprint(f"Data Transfer Analysis for all user", color='grey',
           on_color='on_cyan')
    cprint("======================================= ", color='yellow')
    ComAnalysis_Graph_DT()

    cprint(f"Data Transfer Analysis for selected user", color='grey',
           on_color='on_cyan')
    cprint("======================================= ", color='yellow')
    ComAnalysis_Graph_trans()



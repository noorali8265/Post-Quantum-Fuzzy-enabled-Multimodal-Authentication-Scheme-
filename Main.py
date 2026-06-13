import os
from datetime import time
import psutil
from PySimpleGUI import popup_yes_no
from Subfunctions.Data_transfer import *
from Subfunctions.Get_Data import *
from termcolor import colored

from Subfunctions.VisualizationResults import AnalysisResults


def DT_Analysis():

    # Initialize Number of users
    num_users = [50, 100, 150, 200, 250]

    # Signature verification methods
    sig_model = ['ECDSA', 'HFSHE', 'Zero-trust authentication', 'EBIAS', 'BSHAHA', 'PQFMAu']

    sign_generator = Signature()

    # # Initialize list to store data transfer analysis results
    COM_A = []
    COM_B = []
    COM_C = []
    COM_D = []
    COM_E = []
    COM_F = []

    for i in range(len(num_users)):
        user_data = Registration(num_users=num_users[i])
        owner_data = OwnerData(user_data, sign_generator)

        [Gen_user_1C, Transaction_time_1C, responsiveness_1C, Aggrigation_time_1C, Memory_usage_1C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[0], sign_=sign_generator)
        [Gen_user_2C, Transaction_time_2C, responsiveness_2C, Aggrigation_time_2C, Memory_usage_2C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[1], sign_=sign_generator)
        [Gen_user_3C, Transaction_time_3C, responsiveness_3C, Aggrigation_time_3C, Memory_usage_3C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[2], sign_=sign_generator)
        [Gen_user_4C, Transaction_time_4C, responsiveness_4C, Aggrigation_time_4C, Memory_usage_4C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[3], sign_=sign_generator)
        [Gen_user_5C, Transaction_time_5C, responsiveness_5C, Aggrigation_time_5C, Memory_usage_5C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[4], sign_=sign_generator)
        [Gen_user_6C, Transaction_time_6C, responsiveness_6C, Aggrigation_time_6C, Memory_usage_6C] = Data_transaction(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[5], sign_=sign_generator)

        COM_A.append([Gen_user_1C, Transaction_time_1C, responsiveness_1C, Aggrigation_time_1C, Memory_usage_1C])
        COM_B.append([Gen_user_2C, Transaction_time_2C, responsiveness_2C, Aggrigation_time_2C, Memory_usage_2C])
        COM_C.append([Gen_user_3C, Transaction_time_3C, responsiveness_3C, Aggrigation_time_3C, Memory_usage_3C])
        COM_D.append([Gen_user_4C, Transaction_time_4C, responsiveness_4C, Aggrigation_time_4C, Memory_usage_4C])
        COM_E.append([Gen_user_5C, Transaction_time_5C, responsiveness_5C, Aggrigation_time_5C, Memory_usage_5C])
        COM_F.append([Gen_user_6C, Transaction_time_6C, responsiveness_6C, Aggrigation_time_6C, Memory_usage_6C])

    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_A.npy', COM_A)
    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_B.npy', COM_B)
    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_C.npy', COM_C)
    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_D.npy', COM_D)
    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_E.npy', COM_E)
    np.save(f'{format(os.getcwd())}\\Analysis1\\DT_Analysis\\COM_F.npy', COM_F)

    print(colored(f"[✅] Execution of Data transfer Analysis Completed ",
                  'green', on_color='on_grey'))


def Transaction_Analysis():

    # Initialize Number of users
    num_users = [20, 40, 60, 80, 100]

    # Signature verification methods
    sig_model = ['ECDSA', 'HFSHE', 'Zero-trust authentication', 'EBIAS', 'BSHAHA', 'PQFMAu']

    sign_generator = Signature()

    # # Initialize list to store data transfer analysis results
    COM_A = []
    COM_B = []
    COM_C = []
    COM_D = []
    COM_E = []
    COM_F = []

    Total_user_data = Registration(num_users=250)
    owner_data = OwnerData(Total_user_data, sign_generator)

    for i in range(len(num_users)):

        user_data = random.choices(Total_user_data, k=num_users[i])

        [Gen_user_1C, Transaction_time_1C, responsiveness_1C, Aggrigation_time_1C, Memory_usage_1C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[0], sign_=sign_generator)
        [Gen_user_2C, Transaction_time_2C, responsiveness_2C, Aggrigation_time_2C, Memory_usage_2C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[1], sign_=sign_generator)
        [Gen_user_3C, Transaction_time_3C, responsiveness_3C, Aggrigation_time_3C, Memory_usage_3C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[2], sign_=sign_generator)
        [Gen_user_4C, Transaction_time_4C, responsiveness_4C, Aggrigation_time_4C, Memory_usage_4C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[3], sign_=sign_generator)
        [Gen_user_5C, Transaction_time_5C, responsiveness_5C, Aggrigation_time_5C, Memory_usage_5C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[4], sign_=sign_generator)
        [Gen_user_6C, Transaction_time_6C, responsiveness_6C, Aggrigation_time_6C, Memory_usage_6C] = Data_transaction_sel_user(userdata=user_data, ownerdata=owner_data, sig_methode=sig_model[5], sign_=sign_generator)

        COM_A.append([Gen_user_1C, Transaction_time_1C, responsiveness_1C, Aggrigation_time_1C, Memory_usage_1C])
        COM_B.append([Gen_user_2C, Transaction_time_2C, responsiveness_2C, Aggrigation_time_2C, Memory_usage_2C])
        COM_C.append([Gen_user_3C, Transaction_time_3C, responsiveness_3C, Aggrigation_time_3C, Memory_usage_3C])
        COM_D.append([Gen_user_4C, Transaction_time_4C, responsiveness_4C, Aggrigation_time_4C, Memory_usage_4C])
        COM_E.append([Gen_user_5C, Transaction_time_5C, responsiveness_5C, Aggrigation_time_5C, Memory_usage_5C])
        COM_F.append([Gen_user_6C, Transaction_time_6C, responsiveness_6C, Aggrigation_time_6C, Memory_usage_6C])

    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_A.npy', COM_A)
    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_B.npy', COM_B)
    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_C.npy', COM_C)
    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_D.npy', COM_D)
    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_E.npy', COM_E)
    np.save(f'{format(os.getcwd())}\\Analysis1\\RT_Analysis\\COM_F.npy', COM_F)

    print(colored(f"[✅] Execution of Data transfer Analysis Completed ",
                  'green', on_color='on_grey'))


if __name__ == '__main__':
    # Prompt the user with a popup dialog and store their response in VVV.
    VVV = popup_yes_no("Do you want Complete Execution?")

    # If the user chooses "Yes" , Execute full code
    if VVV == "Yes":

        # Data transfer Analysis
        DT_Analysis()

        # Data transfer for particular users
        Transaction_Analysis()

        # Generate analysis results.
        AnalysisResults()

    # show graph only
    else:
        # If the user chooses "No," skip the data processing steps and only generate analysis results.

        # Generate analysis results.
        AnalysisResults()


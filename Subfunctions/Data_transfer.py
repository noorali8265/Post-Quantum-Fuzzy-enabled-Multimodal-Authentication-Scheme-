from datetime import time
from Subfunctions.Get_Data import *


def Data_transaction(userdata, ownerdata, sig_methode, sign_):
    st_time = time.time()

    # Initialize empty list to store values
    Gen_user = []
    Trans_time = []
    mem = []
    stored_data = []
    pr_ratio = []
    Aggricate_time = []
    # Iterate each user
    for i in range(len(userdata)):
        # Get username and id
        name = userdata[i]['username']
        id = userdata[i]['user_id']

        st_time1 = time.time()
        # write encrypted message in text file
        with open('Temp\\ipfs_data.txt', 'w') as file:
            # Write a string to the file
            for key, value in userdata[i].items():
                file.write(f"{key}: {value}\n")

        ipfs_hash = cloud_setup().upload_file_ipfs('Temp\\ipfs_data.txt')
        end_time1 = time.time()

        Aggricate_time.append(end_time1 - st_time1)
        userdata[i]['ipfs_hash'] = ipfs_hash

        # check username & id present in owner data
        if user_verification(name, id, ownerdata):
            message = userdata[i]['signature_data']
            signature = ownerdata[i]['signature']
            message = fake_signature(message)

            if sign_.verify_signature(signature, message, sig_methode):
                # signature verify ==> True , data transfer to user through blockchain
                Gen_user.append(0)

                # get the hash value of the ipfs
                ipfs_hash = userdata[i]['ipfs_hash']

                data = ownerdata[i]['data']

                # get sender address and private key
                [sender_address, sender_privatekey] = Get_Acc_PKY_Details(0)
                wallet = Get_sender_wallet()
                # get user address
                receiver_address = userdata[i]['address']

                try:
                    # Transfer data through blockchain
                    transaction_time, transaction_mem = transfer_data(data, sender_address, sender_privatekey,
                                                                      wallet, receiver_address)

                    # using hash retrieve the data from ipfs
                    ret_data = cloud_setup().retrieve_file_ipfs(ipfs_hash)

                    Trans_time.append(transaction_time)
                    mem.append(transaction_mem)

                    stored_data.append(data)

                    # ret_data = ret_data.decode('utf-8')
                    #
                    # message = ownerdata[i]['data']
                    # message = fake_user(message)
                    #
                    # if ret_data.split('\r\n')[-2].split(': ')[-1] == message:
                    #     pr_ratio.append(1)

                except:
                    cprint('ERROR', color='grey', on_color='on_red')

            else:
                Gen_user.append(1)

    end_time = time.time()
    total_time = end_time - st_time
    responsiveness = total_time / len(userdata)
    gen_user = Gen_user.count(0) / len(Gen_user)
    false_user = Gen_user.count(1) / len(Gen_user)
    Transaction_time = sum(Trans_time) / len(Trans_time)
    Memory_usage = sum(mem) / len(mem)
    Agg_time = sum(Aggricate_time)/ len(userdata)

    return [gen_user, Transaction_time, responsiveness, Agg_time, Memory_usage]


def Data_transaction_sel_user(userdata, ownerdata, sig_methode, sign_):
    st_time = time.time()

    # Initialize empty list to store values
    Gen_user = []
    Trans_time = []
    pr_ratio = []
    mem = []
    stored_data = []
    Aggricate_time = []

    # Iterate each user
    for i in range(len(userdata)):

        process = psutil.Process(os.getpid())
        # Get username and id
        name = userdata[i]['username']
        id = userdata[i]['user_id']

        st_time1 = time.time()
        # write encrypted message in text file
        with open('Temp\\ipfs_data.txt', 'w') as file:
            # Write a string to the file
            for key, value in userdata[i].items():
                file.write(f"{key}: {value}\n")

        ipfs_hash = cloud_setup().upload_file_ipfs('Temp\\ipfs_data.txt')
        end_time1 = time.time()

        Aggricate_time.append(end_time1 - st_time1)
        userdata[i]['ipfs_hash'] = ipfs_hash

        # check username & id present in owner data
        if user_verification(name, id, ownerdata):
            message = userdata[i]['signature_data']
            signature, data = get_signature_value(name, id, ownerdata)
            message = fake_user(message)

            if sign_.verify_signature(signature, message, sig_methode):
                Gen_user.append(0)

                # get the hash value of the ipfs
                ipfs_hash = userdata[i]['ipfs_hash']

                data = ownerdata[i]['data']

                # get sender address and private key
                [sender_address, sender_privatekey] = Get_Acc_PKY_Details(0)
                wallet = Get_sender_wallet()
                # get user address
                receiver_address = userdata[i]['address']

                try:
                    # Transfer data through blockchain
                    transaction_time, transaction_mem = transfer_data(data, sender_address, sender_privatekey,
                                                                      wallet, receiver_address)
                    # using hash retrieve the data from ipfs
                    data = cloud_setup().retrieve_file_ipfs(ipfs_hash)

                    Trans_time.append(transaction_time)
                    mem.append(transaction_mem)

                    stored_data.append(data)

                except:
                    cprint('ERROR', color='grey', on_color='on_red')

            else:
                Gen_user.append(1)

    end_time = time.time()
    total_time = end_time - st_time
    responsiveness = total_time / len(userdata)
    gen_user = Gen_user.count(0) / len(Gen_user)
    false_user = Gen_user.count(1) / len(Gen_user)
    Transaction_time = sum(Trans_time) / len(Trans_time)
    Memory_usage = sum(mem) / len(mem)
    Agg_time = sum(Aggricate_time) / len(userdata)

    return [gen_user, Transaction_time, responsiveness, Agg_time, Memory_usage]

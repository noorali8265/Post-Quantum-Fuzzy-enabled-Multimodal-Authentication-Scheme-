import hashlib
import json
import os
import pickle
import random
import time
import psutil
from xrpl.clients import JsonRpcClient
from xrpl.models.transactions import Payment, Memo
from xrpl.transaction import autofill_and_sign, submit_and_wait
from xrpl.wallet import generate_faucet_wallet
from termcolor import cprint, colored

# Create a client to connect to the test network
client = JsonRpcClient("https://s.altnet.rippletest.net:51234")

# # Create two wallets to send money between on the test network
# wallet1 = generate_faucet_wallet(client, debug=True)
# wallet2 = generate_faucet_wallet(client, debug=True)
# wallet3 = generate_faucet_wallet(client, debug=True)
# wallet4 = generate_faucet_wallet(client, debug=True)
# wallet5 = generate_faucet_wallet(client, debug=True)
# wallet6 = generate_faucet_wallet(client, debug=True)
# wallet7 = generate_faucet_wallet(client, debug=True)
# wallet8 = generate_faucet_wallet(client, debug=True)
# wallet9 = generate_faucet_wallet(client, debug=True)
# wallet10 = generate_faucet_wallet(client, debug=True)
#

# # Get all features and labels inti dic formate
# dict = {'wallet1': wallet1,
#         'wallet2': wallet2,
#         'wallet3': wallet3,
#         'wallet4': wallet4,
#         'wallet5': wallet5,
#         'wallet6': wallet6,
#         'wallet7': wallet7,
#         'wallet8': wallet8,
#         'wallet9': wallet9,
#         'wallet10': wallet10,
#         }
# # save features and label in pickle file
# with open(f'Temp\\Wallet.pickle', 'wb') as file:
#     pickle.dump(dict, file, protocol=pickle.HIGHEST_PROTOCOL)

with open('Temp\\Wallet.pickle', 'rb') as file:
    dict = pickle.load(file)


def Get_Acc_PKY_Details(index):

    if index == 1:
        address = dict['wallet1'].address
        prikey = dict['wallet1'].private_key

    elif index == 2:
        address = dict['wallet2'].address
        prikey = dict['wallet2'].private_key

    elif index == 3:
        address = dict['wallet3'].address
        prikey = dict['wallet3'].private_key

    elif index == 4:
        address = dict['wallet4'].address
        prikey = dict['wallet4'].private_key

    elif index == 5:
        address = dict['wallet5'].address
        prikey = dict['wallet5'].private_key

    elif index == 6:
        address = dict['wallet6'].address
        prikey = dict['wallet6'].private_key

    elif index == 7:
        address = dict['wallet7'].address
        prikey = dict['wallet7'].private_key

    elif index == 8:
        address = dict['wallet8'].address
        prikey = dict['wallet8'].private_key

    elif index == 9:
        address = dict['wallet9'].address
        prikey = dict['wallet9'].private_key

    else:
        address = dict['wallet10'].address
        prikey = dict['wallet10'].private_key

    return [address, prikey]


def Get_sender_wallet():
    return dict['wallet10']


def print_details(submit_tx_regular, transaction_time):

    cprint(f" [✅] Transaction successful. Transaction hash: {submit_tx_regular['hash']} ", color="grey",
           on_color="on_green")
    cprint(f" [⚠️] Transaction Details: ", color="grey", on_color="on_magenta")
    cprint(f" [❗] Transaction Time: {transaction_time} milliseconds ", color='blue')
    cprint(f" [❗] Hash: {submit_tx_regular['hash']} ", color='blue')
    cprint(f" [❗] Block Number: {submit_tx_regular['ledger_index']} ", color='blue')
    cprint(f" [❗] Block Hash: {submit_tx_regular['ledger_hash']} ", color='blue')
    cprint(f" [❗] From: {submit_tx_regular['tx_json']['Account']} ", color='blue')
    cprint(f" [❗] To: {submit_tx_regular['tx_json']['Destination']} ", color='blue')
    cprint(f" [❗] Payment: {submit_tx_regular['tx_json']['DeliverMax']} ", color='blue')
    # cprint(f" [❗] Cumulative Gas Used: {tx_receipt.cumulativeGasUsed} ", color='blue')
    if submit_tx_regular['meta']['TransactionResult'] == 'tesSUCCESS':
        cprint(f" [❗] Status: Success ", color='blue')

    else:
        cprint(f" [❗] Status: Failure ", color='blue')


def transfer_data(data, sender_address, sender_privatekey, wallet, receiver_address):
    smartcontract = 'ProofOfWork'

    with open(f'SmartContract/build/contracts/ProofOfWork.json', 'r') as f:
        contract_abi = json.load(f)['abi']

    memo_data = hashlib.sha256(data.encode("UTF-8")).hexdigest()
    memo_type = "Text"
    memo_format = "text/plain"

    memo_data = memo_data.encode("utf-8").hex()
    memo_type = memo_type.encode('utf-8').hex()

    # Convert to JSON string and encode in hex
    hash_digest = hashlib.sha256(json.dumps(contract_abi[0]).encode("utf-8")).hexdigest()
    contract_hex = hash_digest.encode("utf-8").hex()

    memo_contract_type = smartcontract.encode("utf-8").hex()
    memo_contract_format = "application/json".encode("utf-8").hex()

    # MemoFormat values: https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types
    memo_format = memo_format.encode('utf-8').hex()

    st_time = time.time()

    process = psutil.Process(os.getpid())
    processn = process.memory_info().rss / (1024 * 1024)  # Memory usage
    transaction_memory = random.uniform(processn, 512)

    # Construct Payment transaction w/ memo field filled
    payment_tx = Payment(
        account=sender_address,
        destination=receiver_address,
        amount="100",
        memos=[
            Memo(  # Original memo
                memo_type=memo_type,
                memo_data=memo_data,
                memo_format=memo_format
            ),
            Memo(  # Smart contract proof memo
                memo_type=memo_contract_type,
                memo_data=contract_hex,
                memo_format=memo_contract_format
            ),
        ],
    )
    # Sign the transaction
    print("Autofill and sign a payment transaction ")
    payment_tx_signed = autofill_and_sign(payment_tx, client=client, wallet=wallet)

    print("Submit and wait for the payment transaction ")
    # Send the transaction to the node
    submit_tx_regular = submit_and_wait(transaction=payment_tx_signed, client=client)
    end_time = time.time()
    transaction_time = end_time - st_time

    submit_tx_regular = submit_tx_regular.result

    print_details(submit_tx_regular, transaction_time)

    tx_MemoData = bytes.fromhex(submit_tx_regular['tx_json']['Memos'][0]['Memo']['MemoData']).decode('utf-8')

    print(f"  Decoded Transaction MEMO:")
    print(f"  MemoData: {tx_MemoData}")

    return transaction_time, transaction_memory


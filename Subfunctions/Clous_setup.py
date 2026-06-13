from termcolor import cprint
import ipfshttpclient


class cloud_setup:
    def upload_file_ipfs(self, file_path):
        cprint('Upload file in IPFS', color='grey', on_color='on_green')
        # Connect to the local IPFS daemon
        client = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001')

        # Upload a text file
        with open(file_path, 'rb') as f:
            res = client.add(f)

        # Return the IPFS hash of the uploaded file
        cprint(f"File added with CID: {res['Hash']}", color='grey', on_color='on_white')

        return res['Hash']

    def retrieve_file_ipfs(self, ipfs_hash):
        # Connect to the local IPFS daemon
        client = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001')

        # Retrieve the text file using its IPFS hash
        with open('Temp\\retrieve_file.txt', 'wb') as file:
            # Write a string to the file
            file.write(client.cat(ipfs_hash))

        with open('Temp\\retrieve_file.txt', 'rb') as f1:
            retrive_data = f1.read()

        cprint('retrieve file from IPFS', color='grey', on_color='on_green')

        return retrive_data
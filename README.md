

## HARDWARE REQUIREMENTS⚙️
<br>
    OS-Windows 11
<br>
    RAM-16GB
<br>
    ROM-More than 100 GB
<br>
    CPU-1.7 Ghz
<br>

## SOFTWARE REQUIREMENTS💻

<b>Software name: </b> Python: Version: <b>3.8</b>([Download link](https://www.python.org/downloads/release/python-386/))<br>
<b>Software name: </b> Pycharm: Version: <b>2023.2.1</b>([Download link](https://www.jetbrains.com/pycharm/download/#section=windows))<br>
<b>Software name: </b> IPFS: Version: <b> 2.7.1 </b>([Download link](https://docs.ipfs.tech/install/ipfs-desktop/#windows))<br>

<br>

## HOW TO RUN➿
    Step 1: Loading the project in PYCHARM
        1. Open pycharm
        2. Go to File, select Open browse the project from your drive and select it. So that the
        project will get loaded into the Pycharm.
        3. For the first time, Pycharm will take some time to load the settings.
        4. Please wait if any process is loading at the bottom of the screen.
        5. Check the Project Interpreter (File -&gt; Settings -&gt; Project Interpreter).
        If this location “(C:\Users\---\AppData\Local\Programs\Python\Python37\python.exe) is
        not presented, then add this ‘python.exe’ from the installed location.

    Step 2: Generate the graphs plotted in the paper
        1. current project window in pycharm, Open ‘Main.py’, and click
        run button.
        2. When you execute this it will ask you to select anyone from two options like Yes (“Full
        analysis +Plots”) and NO (“Plots from pre evaluated data”).
        3. · If you select the first option, it will execute the complete analysis again and
        display the results. It may take time depending on the analysis.

        4. · Second option will display the results from the stored data i.e, mainly to skip the
        execution time.
        [Execution time expected: “Full analysis +Plots” — 48 hr]
        [Execution time expected: “Plots from pre evaluated data” – 30 sec]

## <div align="center">DESCRIPTION</div>

    1: User Registration and Verification (SRC-Main.py : Line NO: 134-157)
        1.1. User/Owner Details - (SRC-Get_Data.py : Line NO: 83-121)
        1.2. Signature Verification - (SRC-Get_Data.py : Line NO: 124-168)

    2: Data Transfer (SRC-BlockChain.py : Line No: 153-205)
        2.1. Data Transfer (For all users) (SRC-Models.py : Line NO: 146-190)
        2.1. Data Transfer (For selected users) (SRC-Models.py : Line NO: 193-240)


<details open>
<summary>Packages Installation</summary>


```bash
pip install -r requirements.txt
```
</details>

#  Download Dataset using this link 
  <b>Dataset - Biometric data </b> ([Download link](https://www.kaggle.com/datasets/ninadmehendale/multimodal-iris-fingerprint-biometric-data))<br>
  <br>





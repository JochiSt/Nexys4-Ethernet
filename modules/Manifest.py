import os
files = [
    "",
]

################################################################################
# add AD HDL reference
folders = [
    "AD_HDL_reference/library/util_gmii_to_rgmii",
    "AD_HDL_reference/library/util_mii_to_rmii",
]

# add verilog ethernet files
folders += [
    "verilog-ethernet/rtl",
    "verilog-ethernet/lib",
]

################################################################################
# loop over the folders and add all verilog files
for folder in folders:
    for root, dirs, filenames in os.walk(folder):
        for filename in filenames:
            if filename.endswith(".v") or filename.endswith(".sv"):
                files.append(os.path.join(root, filename))

if __name__ == "__main__":
    for f in files:
        print(f)
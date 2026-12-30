from Bio import SeqIO

for filename in ["MG1655.gb", "UTI89.gb"]:

    print("\n========================")
    print("FILE:", filename)

    for record in SeqIO.parse(filename, "genbank"):

        print("Genome ID:", record.id)
        print("Sequence length:", len(record.seq), "bp")
        print("Total features:", len(record.features))

        cds_count = 0

        for feature in record.features:

            if feature.type == "CDS":
                cds_count += 1

        print("CDS count:", cds_count)

        print("\nFirst 5 CDS annotations:")

        shown = 0

        for feature in record.features:

            if feature.type == "CDS":

                print(feature.qualifiers)

                shown += 1

                if shown == 5:
                    break

        print("\nSearching entire file for gyrB...")

        with open(filename, "r") as f:
            text = f.read().lower()

        print("gyrB appears in file:", "gyrb" in text)
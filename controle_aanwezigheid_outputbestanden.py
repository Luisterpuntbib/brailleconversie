import os

root_dir = ''

boeknummers = []

# boeknummers verzamelen
for boeknummer in os.listdir(root_dir):
    boekpad = os.path.join(root_dir, boeknummer)
    if not os.path.isdir(boekpad):
        continue  # Sla bestanden over, alleen mappen zijn boeknummers

    boeknummers.append(boeknummer)

    heeft_brf = False
    heeft_html = False

    # per boeknummer controleren of er minimaal één exemplaar van ieder formaat aanwezig is
    for subdir, _, files in os.walk(boekpad):
        for file in files:
            if file.endswith(".brf"):
                heeft_brf = True
            if file.endswith(".xhtml"):
                heeft_html = True
        # Stop met zoeken als beide gevonden zijn
        if heeft_brf and heeft_html:
            break

    # resultaten printen in console
    if heeft_brf:
        print(f'OK. Boeknummer {boeknummer} heeft BRFs!')
    else:
        print(f'FOUT! Boeknummer {boeknummer} heeft geen BRFs!')

    if heeft_html:
        print(f'OK. Boeknummer {boeknummer} heeft HTML!')
    else:
        print(f'FOUT! Boeknummer {boeknummer} heeft geen HTML!')


'''

Dit script activeert de braille-conversietool. In principe hoeft alleen het pad van de hoofdmap te worden aangepast, mits de hoofdmap met daarin dit script de volgende indeling heeft:

Hoofdmap
├── conversietool
└── bestandsmap
	└── input
		└── [boeknummer]
			└── [inputbestand]
	└── output
		└── [boeknummer]

Per uitvoering van het script kunnen de variabelen boeknummers, input_extensie en output_extensies naar voorkeur worden aangepast.
De variabelen boeknummers en output_extensies zijn lists of strings met één of meerdere waarden, input_extensie is altijd één string.

Verwante scripts, uit te voeren vanuit dezelfde hoofdmap:
	- edit_filenames.py: eventueel vooraf uit te voeren als het input bestand daisy-xml is, dit script normaliseert de bestandsnaam (17931_daisy_aangeraakt_door_goden.xml -> 17931_aangeraakt_door_goden.xml)
	- controle_aanwezigheid_outputbestanden.py: eventueel achteraf uit te voeren; rudimentaire vorm van logging om te checken of de conversies zijn geslaagd (staan ook in minder compacte vorm in de console als dit script wordt uitgevoerd)

'''

import os
import subprocess
from tqdm import tqdm

# boeknummers = ["15501", "15502", "15504", "15521", "15536", "18016", "18017", "18020", "60556", "60571"] # input is altijd een lijst met boeknummers -> error ebraille 18016, 60571
boeknummers = ["60571"]
input_extensie = "xml" # xml of odt
output_extensies = ["ebraille"]#, "brf"] # output is altijd een lijst met output-extensies -> outputbestandsnaam is afhankelijk van inputbestandsnaam
# ter indicatie: twee outputformaten (html/ebraille, brf) voor tien testboeken (obv xml) duurde ongeveer 11 minuten, brf duurt het langst

# paden bepalen (alleen de hoofdmap hoeft te worden aangepast)
hoofdmap = ""

conversietool_pad = os.path.join(hoofdmap, "conversietool/")
logs_pad = os.path.join(hoofdmap, "conversietool/logs/")


def conversietool_aanroepen(conversietool_pad, logs_pad, output_extensie, input_bestand, output_pad):
	'''
	Conversietool aanroepen door input commando samen te stellen en paramters toe te voegen
	Voorbeeld cmd-prompt: jre/bin/java '-Dorg.daisy.pipeline.logdir=logs/' -jar main.jar brf test/input/17931.odt test/output/odt_brf_1/ --dots 8 --duplex true
	'''
	os.chdir(os.path.dirname(conversietool_pad))

	if output_extensie == "xml":
		output_extensie = "dtbook"

	# commando samenstellen
	command = [
	os.path.join(conversietool_pad, "jre/bin/java"),
	f"-Dorg.daisy.pipeline.logdir={logs_pad}",
	'-jar', 'main.jar',
	output_extensie, input_bestand, output_pad,
	# '--dots', '8',
	'--duplex', 'true'
	# '--maximum-number-of-sheets ...', '112'
	]

	# commando runnen
	try:
		conversie_output = subprocess.run(command, capture_output=True, text=True)

		if conversie_output.stderr:
			print(conversie_output.stderr)
		else:
			print(f"{output_bestand_naam} staat in {output_pad}")

	except subprocess.CalledProcessError as e:
		print(e.stderr)

# totaal aantal conversies berekenen voor de voortgangsbalk
totaal_conversies = len(boeknummers) * len(output_extensies)

# Loop over alle boeknummers, stel per boeknummer het pad van het inputbestand vast, voortgangsbalk toegevoegd
with tqdm(total=totaal_conversies, desc="Conversies uitvoeren", unit="conversie") as pbar:
	for boeknummer in boeknummers:
		input_pad = os.path.join(hoofdmap, "bestandsmap/input/", boeknummer)
		input_bestand_naam = f"{boeknummer}.{input_extensie}"
		input_bestand = os.path.join(input_pad, input_bestand_naam)

		# Controleren of de opgegeven bestandsnaam aanwezig is (zowel 15501.xml als 15501_daisy_Fluister.xml wordt gevonden, als begin en eind maar klopt)
		gevonden_bestand = None
		for bestand in os.listdir(input_pad):
			if bestand.startswith(boeknummer) and bestand.endswith(input_extensie):
				gevonden_bestand = bestand
				input_bestand = os.path.join(input_pad, gevonden_bestand)
				break

		# Als er een bestand is gevonden, wordt de conversietool aangeroepen voor iedere output-extensie
		if gevonden_bestand:
			for extensie in output_extensies:
				output_pad = os.path.join(hoofdmap, "bestandsmap/output/", boeknummer, extensie)
				os.makedirs(output_pad, exist_ok=True)
				print(f"\n\nGenereren van {extensie}-versie van boeknummer {boeknummer}...")
				conversietool_aanroepen(conversietool_pad, logs_pad, extensie, input_bestand, output_pad)
				pbar.update(1) # voortgang bijwerken
		else:
			print(f"Bestand {input_bestand_naam} werd niet gevonden in {input_pad}.")
			pbar.update(len(output_extensies))  # overslaan maar toch voortgang bijwerken

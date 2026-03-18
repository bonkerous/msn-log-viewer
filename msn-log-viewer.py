import argparse
import xml.etree.ElementTree as ET

cmdparser = argparse.ArgumentParser(
    description="MSN Log Viewer",
    epilog="usage: py msn-log-viewer.py [-h] logfile.xml"
)

cmdparser.add_argument(
    "logfile",
    type=str,
    help="Log file to view"
)

cmdargs=cmdparser.parse_args()

tree = ET.parse(cmdargs.logfile)
root = tree.getroot()

for i in root:
    data = f"{i[0][0].attrib["FriendlyName"]} at {i.attrib["Date"]} {i.attrib["Time"]}\n{i[2].text}\n"
    print(data)
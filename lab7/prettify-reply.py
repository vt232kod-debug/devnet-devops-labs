# Usage: python3 prettify-reply.py <session-log> <message-id>
# Finds the rpc-reply with the given message-id in a saved NETCONF session and prints it formatted.
import re
import sys
import xml.dom.minidom

text = open(sys.argv[1]).read()
for part in text.split("]]>]]>"):
    m = re.search(r'<rpc-reply[^>]*message-id="%s".*</rpc-reply>' % re.escape(sys.argv[2]), part, re.S)
    if m:
        print(xml.dom.minidom.parseString(m.group(0)).toprettyxml(indent="  "))
        break
else:
    print("reply not found")

#!/usr/bin/env python3

import argparse
import xml.sax

class SimpleHandler(xml.sax.handler.ContentHandler):
  def __init__(self):
    xml.sax.handler.ContentHandler.__init__(self)

  def startElement(self, name, attrs):
    print('Start element:', name)
    print('Attributes: {', end=' ')
    for (name, value) in list(attrs.items()):
      print(' %s="%s"' % (name, xml.sax.saxutils.escape(value)), end=' ')
    print('}')

  def endElement(self, name):
    print('End element:', name)

  def startDocument(self):
    print('Start document')
      
  def endDocument(self):
    print('End document')

  def characters(self, content):
    print('Characters: ', xml.sax.saxutils.escape(content))




parser = xml.sax.make_parser()
parser.setContentHandler(SimpleHandler())

arg_parser = argparse.ArgumentParser(description='Oh Hell XML parser')

arg_parser.add_argument('xml_file',
                        help='XML game file')

args = arg_parser.parse_args()

parser.parse(args.xml_file)



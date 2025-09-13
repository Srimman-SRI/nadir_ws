import sys
if sys.prefix == '/Library/Frameworks/Python.framework/Versions/3.11':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/Users/srimmanmaheswaran/nidar_ws/install/skysentinals'

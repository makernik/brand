import sys
import paths   # repo-relative locations; puts source/ and source/lib/ on sys.path
import fontglyph                                              # import first so r7 and r6 reuse this copy
assert fontglyph.__file__.startswith(paths.SOURCE), fontglyph.__file__
import r7
from r7 import *

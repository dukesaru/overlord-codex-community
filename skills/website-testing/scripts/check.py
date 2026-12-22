import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'universal-quality-control/scripts'))
from support import *
def test(c,d):
    replay(c,d,'web')
run(test)

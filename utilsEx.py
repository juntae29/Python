import sys
import time

def debug(str):
    try:
        if sys.stdout:
            sys.stdout.write('%s:%s\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), str))
            # sys.stdout.write('%s\n' % str)
            sys.stdout.flush()
    except:
        pass
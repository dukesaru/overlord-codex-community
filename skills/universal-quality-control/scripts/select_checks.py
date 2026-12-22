"""Return unique test owners for explicit changed behaviors. Never starts a test."""
import sys
groups={'gameplay-testing':'movement gameplay game-frame','brand-export-testing':'branding palette image-export','website-testing':'navigation form responsive','video-playback-testing':'playback frames audio','research-prototype-testing':'citation trace variants'}
lookup={k:n for n,v in groups.items() for k in v.split()}
if __name__=='__main__':
    try:
        for key in dict.fromkeys(lookup[x] for x in sys.argv[1:]): print(key)
    except KeyError as e: sys.exit('Unknown outcome '+str(e))

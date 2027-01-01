from ava import *
import sys;sys.path.insert(0,D+'/../lag')
import voz
for sid,sp in((5,.95),(6,.95),(7,.95),(8,.95),(9,.95)):avalia(f'supertonic {sid} x{sp}',lambda t:voz.say(t,sid,sp,10))

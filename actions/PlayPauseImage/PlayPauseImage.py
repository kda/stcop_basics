# Import StreamController modules
from src.backend.PluginManager.ActionBase import ActionBase
#from src.backend.DeckManagement.DeckController import DeckController
#from src.backend.PageManagement.Page import Page
#from src.backend.PluginManager._PluginBase import PluginBase

from PIL import Image, ImageDraw
from mpd import MPDClient

# Import python modules
#import os

# Import gtk modules - used for the config rows
#import gi
#gi.require_version("Gtk", "4.0")
#gi.require_version("Adw", "1")
#from gi.repository import Gtk, Adw

# TODO: add support for different states to display

class PlayPauseImage(ActionBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._mpdc = MPDClient()
        try:
            self._mpdc.connect('localhost', '6600')
        except Exception as err:
            print(f'Unexpected {err=}, {type(err)=}')
            self._mpdc = None
        
    def on_tick(self) -> None:
        if self._mpdc is None:
            return
        #icon_path = os.path.join(self.plugin_base.PATH, "assets", "info.png")
        #self.set_media(media_path=icon_path, size=0.75)
        mpdcStatus = self._mpdc.status()
        if not set(['state']).issubset(mpdcStatus):
            print(f'Invalid mpdcStatus {mpdcStatus}')
            self._mpdc = None
            return
        # TODO: optimize for only on state change
        #print(f'valid mpdcStatus {mpdcStatus}')
        #self.set_center_label(f'{mpdcStatus["state"]}')
        #image = Image.new('RGBA', (144, 144), (255, 255, 255, 0))
        image = Image.new("RGBA", (256, 256))
        draw = ImageDraw.Draw(image)
        width = image.size[0]
        height = image.size[1]
        #print(f'width: {width} height: {height}')
        #draw.rectangle([0, 0, width, height], fill='black', outline='black')
        #print(f'valid mpdcStatus["state"] {mpdcStatus["state"]}')
        if mpdcStatus['state'] == 'play':
            draw.rectangle([width/5, 0, (width/5)*2, height], fill='white', outline='white')
            draw.rectangle([(width/5) * 3, 0, (width/5)*4, height], fill='white', outline='white')
            #print(f'valid drew play')
        else:
            draw.polygon([(0, 0), (width, height/2), (0, height)], fill='white', outline='white')
            #print(f'valid drew pause')
        self.set_media(image)
        
    #def on_key_down(self) -> None:
    #    #print("Key down")
    #    ;

    #def on_key_up(self) -> None:
    #    #print("Key up")
    #    ;

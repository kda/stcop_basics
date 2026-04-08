# Import StreamController modules
from src.backend.PluginManager.PluginBase import PluginBase
from src.backend.PluginManager.ActionHolder import ActionHolder

# Import actions
from .actions.SimpleAction.SimpleAction import SimpleAction
from .actions.PlayPauseImage.PlayPauseImage import PlayPauseImage

class PluginTemplate(PluginBase):
    def __init__(self):
        super().__init__()

        # Register actions
        self.simple_action_holder = ActionHolder(
            plugin_base = self,
            action_base = SimpleAction,
            action_id = "dev_core447_Template::SimpleAction", # Change this to your own plugin id
            action_name = "Simple Action",
        )
        self.add_action_holder(self.simple_action_holder)

        self.play_pause_image_holder = ActionHolder(
            plugin_base = self,
            action_base = PlayPauseImage,
            action_id = "net_birdbrain_mpd::PlayPauseImage",
            action_name = "Play Pause Image",
        )
        self.add_action_holder(self.play_pause_image_holder)

        # Register plugin
        self.register(
            plugin_name = "MPD",
            github_repo = "https://github.com/kda/streamcontroller_plugin_mpd",
            plugin_version = "0.1.0",
            app_version = "1.1.1-alpha"
        )

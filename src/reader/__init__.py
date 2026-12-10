from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widgets import Footer, TextArea, Header, ContentSwitcher, TabbedContent, Markdown, TabPane

from textual.color import Color
from textualeffects.effects import EffectType
from textualeffects.widgets import EffectLabel, Static, SplashScreen
#from textual.containers import Horizontal, VerticalScroll
import time
import os

#from terminaltexteffects.effects.effect_slide import Slide
from terminaltexteffects.utils.graphics import Color
import subprocess

Faulkner_quote = "“The best fiction is far more true than any journalism.”\n \n-- William Faulkner" \
"                              \n" \
"                              \n" \
"                              \n" \
"                              \n" \
"                              \n" 

t_storm_effect: EffectType = "Thunderstorm"
t_storm_config = {
    "storm_time": 3000, 
    "lightning_color": Color("28CC1F")
}
    
b_hole_config = {
    #"blackhole_color": "#0948F4",
    #"final_gradient_stops": [255, 255, 255],
}

class TestApp(App):

    CSS = """
    Screen {
        align: center middle;
        
    }

    Label {
        /* margin:1 1;
        width: 100%;
        height: 100%;
        background: $panel;
        border: tall $primary;
        content-align: center middle; */
    }

    .text_area {
        visibility: hidden;
    
    }

    #write_area {
        background: #292525;
        border: wide white;
        width: 100;
        }

    #read_area {
        background: #292525;
        border: wide white;
        width: 100;
        height: 55;
        }

    #center {
        align: center middle;
        }
    #content_tab {
        align: center middle;
        }
    """

    # #thunder {
    #     background: blue 50%;
    #     border: wide white;
    #     width: auto;
    # }
    # """

    BINDINGS = [("o", "open_file", "open file")]



    def compose(self) -> ComposeResult:
        with TabbedContent():
            with TabPane("Read", id="center"):
                #print("hello")
                #yield label
                #yield VerticalScroll(Static(text))
                yield Static(id="read_area")
                #yield Markdown("LETO")
        
            with TabPane("Write", id="content_tab"):
                yield TextArea(id="write_area")
                #yield Markdown("JESSICA")

        #yield Header()
        yield Footer()

    def action_open_file(self):
        subprocess.Popen("explorer")
            


    def on_mount(self) -> None:
        #text = ("Hello World! " * 5 + "\n") * 10
        b_hole_effect : EffectType = "Blackhole"
        b_hole = self.push_screen(SplashScreen(Faulkner_quote, effect=b_hole_effect, config=b_hole_config))
        #b_hole.styles.border = ("heavy", "black")
        
def main():
    app = TestApp()
    app.run()

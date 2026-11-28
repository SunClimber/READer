from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.widgets import Footer, TextArea, Header, ContentSwitcher, TabbedContent, Markdown, TabPane

from textual.color import Color
from textualeffects.effects import EffectType
from textualeffects.widgets import EffectLabel, Static, SplashScreen
from textual.containers import Horizontal, VerticalScroll
import time
import os

from terminaltexteffects.effects.effect_slide import Slide
from terminaltexteffects.utils.graphics import Color

text = ('''The jet of red light, his own Stunning Spell, bounced back at him. Harry scrambled back behind
the fountain and one of the goblin’s ears went flying across the room.
“Potter, I’m going to give you one chance!” shouted Bellatrix. “Give me the prophecy - roll it
out towards me now - and I may spare your life!”
“Well, you’re going to have to kill me, because it’s gone!” Harry roared and, as he shouted it,
pain seared across his forehead; his scar was on fire again, and he felt a surge of fury that was
quite unconnected with his own rage. “And he knows!’” said Harry, with a mad laugh to match
Bellatrix’s own. “Your dear old mate Voldemort knows it’s gone! He’s not going to be happy
with you, is he?”
“What? What do you mean?” she cried, and for the first time there was fear in her voice.
“The prophecy smashed when I was trying to get Neville up the steps! What do you think
Voldemort’ll say about that, then?
His scar seared and burned… the pain of it was making his eyes stream…
“LIAR!” she shrieked, but he could hear the terror behind the anger now. “YOU’VE GOT IT,
POTTER, AND YOU WILL GIVE IT TO ME! Accio prophecy! ACCIO PROPHECY!”
Harry laughed again because he knew it would incense her, the pain building in his head so badly
he thought his skull might burst. He waved his empty hand from behind the one-eared goblin and
withdrew it quickly as she sent another jet of green light flying at him.
“Nothing there!” he shouted. “Nothing to summon! It smashed and nobody heard what it said,
tell your boss that!”
“No!” she screamed. “It isn’t true, you’re lying! MASTER, I TRIED, I TRIED - DO NOT
PUNISH ME”
“Don’t waste your breath!” yelled Harry, his eyes screwed up against the pain in his scar, now
more terrible than ever. “He can’t hear you from here!”
“Can’t I, Potter?” said a high, cold voice.
Harry opened his eyes.
Tall, thin and black-hooded, his terrible snakelike face white and gaunt, his scarlet, slit-pupilled
eyes staring… Lord Voldemort had appeared in the middle of the hall, his wand pointing at
Harry who stood frozen, quite unable to move.
“So, you smashed my prophecy?” said Voldemort softly, staring at Harry with those pitiless red”
eyes. “No, Bella, he is not lying… I see the truth looking at me from within his worthless
mind… months of preparation, months of effort… and my Death Eaters have let Harry Potter
thwart me again”
“Master, I am sorry I knew not, I was fighting the Animagus Black!” sobbed Bellatrix, flinging
herself down at Voldemort’s feet as he paced slowly nearer. “Master, you should know”
“Be quiet, Bella,” said Voldemort dangerously. “I shall deal with you in a moment. Do you think
I have entered the Ministry of Magic to hear your sniveling apologies?”
“But Master - he is here - he is below”
Voldemort paid no attention.
“I have nothing more to say to you, Potter,” he said quietly. “You have irked me too often, for
too long. AVADA KEDAVRA!”
Harry had not even opened his mouth to resist; his mind was blank, his wand pointing uselessly
at the floor.
But the headless golden statue of the wizard in the fountain had sprung alive, leaping from its
plinth to land with a crash on the floor between Harry and Voldemort. The spell merely glanced
off its chest as the statue flung out its arms to protect Harry.
“What -?” cried Voldemort, staring around. And then he breathed, “Dumbledore!”
Harry looked behind him, his heart pounding. Dumbledore was standing in front of the golden
gates.
Voldemort raised his wand and another jet of green light streaked at Dumbledore, who turned
and was gone in a whirling of his cloak. Next second, he had reappeared behind Voldemort and
waved his wand towards the remnants of the fountain. The other statues sprang to life. The statue
of the witch ran at Bellatrix, who screamed and sent spells streaming uselessly off its chest,
before it dived at her, pinning her to the floor. Meanwhile, the goblin and the house-elf scuttled
towards the fireplaces set along the wall and the one-armed centaur galloped at Voldemort, who
vanished and reappeared beside the pool. The headless statue thrust Harry backwards, away from
the fight, as Dumbledore advanced on Voldemort and the golden centaur cantered around them
both.
“It was foolish to come here tonight, Tom,” said Dumbledore calmly. “The Aurors are on their
way”
“By which time I shall be gone, and you will be dead!” spat Voldemort. He sent another killing
curse at Dumbledore but missed, instead hitting the security guard’s desk, which burst into
flame.
''')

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

# class TextWindow():


#     def compose(self)->ComposeResult:
#         text_area = TextArea()

#         yield text_area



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

    #read_area {
        background: #292525;
        border: wide white;
        width: 100;
        }

    #center {
        align: center middle;
        }
    #content_tab {
        }
    """

    # #thunder {
    #     background: blue 50%;
    #     border: wide white;
    #     width: auto;
    # }
    # """

    #BINDINGS = [("e", "toggle_effect", "toggling thunderstorm")]



    def compose(self) -> ComposeResult:
        #label = EffectLabel(text, effect=t_storm_effect, config=t_storm_config)
        #label.styles.border = ("heavy", "black")
        #label.styles.height = 50
        # self.styles.opacity = 0

        # with Horizontal(id="buttons"):  
                    
        #     yield Tabs(
        #         Tab("Read", id="read"),   
        #         Tab("Write", id="write"),
        #         )

        with TabbedContent():
            with TabPane("Read", id="center"):
                #print("hello")
                #yield label
                #yield VerticalScroll(Static(text))
                yield Static(text, id="read_area")
                #yield Markdown("LETO")
        
            with TabPane("Write"):
                yield TextArea(id="read_area")
                #yield Markdown("JESSICA")
        
        #yield TextArea(id = "text_area")

        #yield Header()
        yield Footer()
        # with ContentSwitcher(initial="TextArea"):
        #     yield TextArea(id="text_area")
        #     with VerticalScroll(id="markdown"):
        #time.sleep(10)
        #yield label

        #def action_toggle_effect(self):
    def on_mount(self) -> None:
        #text = ("Hello World! " * 5 + "\n") * 10
        b_hole_effect : EffectType = "Blackhole"
        #b_hole = self.push_screen(SplashScreen(Faulkner_quote, effect=b_hole_effect, config=b_hole_config))
        #b_hole.styles.border = ("heavy", "black")
        

    # def on_tabs_tab_activated(self, event: Tabs.TabEnabled) -> None:
    #     """Handle TabActivated message sent by Tabs."""
        
    #     #label = self.query_one(Label)
                
    #     # if event.tab is None:   
    #     #     # When the tabs are cleared, event.tab will be None     
    #     #     label.visible = False
                    
    #     # else:
    #     #     label.visible = True    
    #     #     label.update(event.tab.label)   

    #     tab_id = event.tabs.id
    #     print(tab_id)

    #     if tab_id == "read":
    #         print("read")
    #         self.add_class("text_area")
    #     elif tab_id == "write":
    #         self.remove_class("text_area")
    #         print("write")

                    

# config = {
#     "search_duration": 100,
#     "spotlight_count": 3,
# }


# class SplashEffect(App):

#     def on_mount(self) -> None:
#         text = ("Hello World! " * 5 + "\n") * 10
#         self.push_screen(SplashScreen(text, effect=effect))

#     def compose(self) -> ComposeResult:
#         yield TextArea(("Main content" * 5 + "\n") * 10)

def main():
    app = TestApp()
    app.run()



# def main():
#     app = SplashEffect()
#     app.run()
#!/usr/bin/env python3
"""
Simple Emoji Keyboard - NO MULTIPLE WINDOWS!
"""

import sys
import os
import json
import argparse
from PySide6 import QtCore, QtGui, QtWidgets

# Emoji dictionary: description -> emoji
EMOJI_DICT = {
    "grinning face": "😀", "grinning face with big eyes": "😃", "grinning face with smiling eyes": "😄", "beaming face with smiling eyes": "😁", "squinting face with laughter": "😆", "grinning face with sweat": "😅", "rolling on the floor laughing": "😂", "laughing": "🤣", "smiling face with smiling eyes": "😊", "smiling face with halo": "😇", "slightly smiling face": "🙂", "upside down face": "🙃", "winking face": "😉", "relieved face": "😌", "smiling face with heart eyes": "😍", "smiling face with hearts": "🥰", "face blowing a kiss": "😘", "kissing face": "😗", "kissing face with smiling eyes": "😙", "kissing face with closed eyes": "😚", "face savoring food": "😋", "face with tongue": "😛", "squinting face with tongue": "😝", "winking face with tongue": "😜", "zany face": "🤪", "raised eyebrow": "🤨", "face with monocle": "🧐", "nerd face": "🤓", "smiling face with sunglasses": "😎", "star struck": "🤩", "partying face": "🥳", "smirking face": "😏", "unamused face": "😒", "disappointed face": "😞", "pensive face": "😔", "worried face": "😟", "confused face": "😕", "slightly frowning face": "🙁", "frowning face": "☹️", "persevering face": "😣", "confounded face": "😖", "tired face": "😫", "weary face": "😩", "pleading face": "🥺", "crying face": "😢", "loudly crying face": "😭", "face with steam from nose": "😤", "angry face": "😠", "pouting face": "😡", "face with symbols on mouth": "🤬", "exploding head": "🤯", "flushed face": "😳", "hot face": "🥵", "cold face": "🥶", "face screaming in fear": "😱", "fearful face": "😨", "anxious face with sweat": "😰", "sad but relieved face": "😥", "downcast face with sweat": "😓", "hugging face": "🤗", "thinking face": "🤔", "face with hand over mouth": "🤭", "shushing face": "🤫", "lying face": "🤥", "face without mouth": "😶", "neutral face": "😐", "expressionless face": "😑", "grimacing face": "😬", "face with rolling eyes": "🙄", "hushed face": "😯", "frowning face with open mouth": "😦", "anguished face": "😧", "open mouth": "😮", "astonished face": "😲", "yawning face": "🥱", "sleeping face": "😴", "drooling face": "🤤", "sleepy face": "😪", "dizzy face": "😵", "zipper mouth face": "🤐", "woozy face": "🥴", "nauseated face": "🤢", "face vomiting": "🤮", "sneezing face": "🤧", "face with medical mask": "😷", "face with thermometer": "🤒", "face with head bandage": "🤕", "money mouth face": "🤑", "cowboy hat face": "🤠", "smiling face with horns": "😈", "angry face with horns": "👿", "ogre": "👹", "goblin": "👺", "clown face": "🤡", "pile of poo": "💩", "ghost": "👻", "skull": "💀", "skull and crossbones": "☠️", "alien": "👽", "alien monster": "👾", "robot": "🤖", "jack o lantern": "🎃", "grinning cat": "😺", "grinning cat with smiling eyes": "😸", "cat with tears of joy": "😹", "smiling cat with heart eyes": "😻", "cat with wry smile": "😼", "kissing cat": "😽", "weary cat": "🙀", "crying cat face": "😿", "pouting cat": "😾",
    
    "red heart": "❤️", "orange heart": "🧡", "yellow heart": "💛", "green heart": "💚", "blue heart": "💙", "purple heart": "💜", "black heart": "🖤", "white heart": "🤍", "brown heart": "🤎", "broken heart": "💔", "heart exclamation": "❣️", "two hearts": "💕", "revolving hearts": "💞", "beating heart": "💓", "growing heart": "💗", "sparkling heart": "💖", "heart with arrow": "💘", "heart with ribbon": "💝", "heart decoration": "💟",
    
    "waving hand": "👋", "raised back of hand": "🤚", "hand with fingers splayed": "🖐️", "raised hand": "✋", "vulcan salute": "🖖", "ok hand": "👌", "pinching hand": "🤏", "victory hand": "✌️", "crossed fingers": "🤞", "love you gesture": "🤟", "sign of the horns": "🤘", "call me hand": "🤙", "backhand index pointing left": "👈", "backhand index pointing right": "👉", "backhand index pointing up": "👆", "middle finger": "🖕", "backhand index pointing down": "👇", "index pointing up": "☝️", "thumbs up": "👍", "thumbs down": "👎", "oncoming fist": "👊", "raised fist": "✊", "left facing fist": "🤛", "right facing fist": "🤜", "clapping hands": "👏", "raising hands": "🙌", "open hands": "👐", "palms up together": "🤲", "handshake": "🤝", "folded hands": "🙏", "writing hand": "✍️", "nail polish": "💅", "selfie": "🤳", "flexed biceps": "💪", "mechanical arm": "🦾", "mechanical leg": "🦿", "leg": "🦵", "foot": "🦶", "ear": "👂", "ear with hearing aid": "🦻", "nose": "👃", "brain": "🧠", "tooth": "🦷", "bone": "🦴", "eyes": "👀", "eye": "👁️", "tongue": "👅", "mouth": "👄", "kiss mark": "💋", "drop of blood": "🩸",
    
    "red apple": "🍎", "pear": "🍐", "orange": "🍊", "lemon": "🍋", "banana": "🍌", "watermelon": "🍉", "grapes": "🍇", "strawberry": "🍓", "blueberries": "🫐", "melon": "🍈", "cherries": "🍒", "peach": "🍑", "mango": "🥭", "pineapple": "🍍", "coconut": "🥥", "kiwi fruit": "🥝", "tomato": "🍅", "eggplant": "🍆", "avocado": "🥑", "broccoli": "🥦", "leafy greens": "🥬", "cucumber": "🥒", "hot pepper": "🌶️", "bell pepper": "🫑", "ear of corn": "🌽", "carrot": "🥕", "olive": "🫒", "garlic": "🧄", "onion": "🧅", "potato": "🥔", "roasted sweet potato": "🍠", "croissant": "🥐", "baguette bread": "🥖", "bread": "🍞", "pretzel": "🥨", "bagel": "🥯", "cheese wedge": "🧀", "egg": "🥚", "cooking": "🍳", "butter": "🧈", "pancakes": "🥞", "waffle": "🧇", "bacon": "🥓", "meat": "🥩", "poultry leg": "🍗", "meat on bone": "🍖", "hot dog": "🌭", "hamburger": "🍔", "french fries": "🍟", "pizza": "🍕", "flatbread": "🫓", "stuffed flatbread": "🥙", "taco": "🌮", "burrito": "🌯", "tamale": "🫔", "green salad": "🥗", "shallow pan of food": "🥘", "fondue": "🫕", "canned food": "🥫", "spaghetti": "🍝", "steaming bowl": "🍜", "pot of food": "🍲", "curry rice": "🍛", "sushi": "🍣", "bento box": "🍱", "dumpling": "🥟", "oyster": "🦪", "fried shrimp": "🍤", "rice ball": "🍙", "cooked rice": "🍚", "rice cracker": "🍘", "fish cake with swirl": "🍥", "fortune cookie": "🥠", "moon cake": "🥮", "dango": "🍢", "soft ice cream": "🍡", "shaved ice": "🍧", "ice cream": "🍨", "soft ice cream": "🍦", "pie": "🥧", "cupcake": "🧁", "shortcake": "🍰", "birthday cake": "🎂", "custard": "🍮", "lollipop": "🍭", "candy": "🍬", "chocolate bar": "🍫", "popcorn": "🍿", "doughnut": "🍩", "cookie": "🍪", "chestnut": "🌰", "peanuts": "🥜", "honey pot": "🍯",
    
    "dog face": "🐶", "cat face": "🐱", "mouse face": "🐭", "hamster": "🐹", "rabbit face": "🐰", "fox": "🦊", "bear": "🐻", "panda": "🐼", "koala": "🐨", "tiger face": "🐯", "lion": "🦁", "cow face": "🐮", "pig face": "🐷", "pig nose": "🐽", "frog": "🐸", "monkey face": "🐵", "see no evil monkey": "🙈", "hear no evil monkey": "🙉", "speak no evil monkey": "🙊", "monkey": "🐒", "gorilla": "🦍", "orangutan": "🦧", "chicken": "🐔", "penguin": "🐧", "bird": "🐦", "baby chick": "🐤", "hatching chick": "🐣", "front facing baby chick": "🐥", "duck": "🦆", "eagle": "🦅", "owl": "🦉", "bat": "🦇", "wolf": "🐺", "boar": "🐗", "horse face": "🐴", "unicorn": "🦄", "honeybee": "🐝", "bug": "🐛", "butterfly": "🦋", "snail": "🐌", "lady beetle": "🐞", "ant": "🐜", "mosquito": "🦟", "cricket": "🦗", "spider": "🕷️", "spider web": "🕸️", "scorpion": "🦂", "turtle": "🐢", "snake": "🐍", "lizard": "🦎", "sauropod": "🦖", "t rex": "🦕", "octopus": "🐙", "squid": "🦑", "shrimp": "🦐", "lobster": "🦞", "crab": "🦀", "blowfish": "🐡", "fish": "🐠", "tropical fish": "🐟", "dolphin": "🐬", "spouting whale": "🐳", "whale": "🐋", "shark": "🦈", "crocodile": "🐊", "tiger": "🐅", "leopard": "🐆", "zebra": "🦓", "elephant": "🐘", "hippopotamus": "🦛", "rhinoceros": "🦏", "camel": "🐪", "two hump camel": "🐫", "giraffe": "🦒", "kangaroo": "🦘", "water buffalo": "🐃", "ox": "🐂", "cow": "🐄", "horse": "🐎", "pig": "🐖", "ram": "🐏", "ewe": "🐑", "llama": "🦙", "goat": "🐐", "deer": "🦌", "dog": "🐕", "poodle": "🐩", "guide dog": "🦮", "service dog": "🐕‍🦺", "cat": "🐈", "rooster": "🐓", "turkey": "🦃", "peacock": "🦚", "parrot": "🦜", "swan": "🦢", "flamingo": "🦩", "dove": "🕊️", "rabbit": "🐇", "raccoon": "🦝", "skunk": "🦨", "badger": "🦡", "otter": "🦦", "sloth": "🦥", "mouse": "🐁", "rat": "🐀", "chipmunk": "🐿️", "hedgehog": "🦔",
    
    "watch": "⌚", "mobile phone": "📱", "mobile phone with arrow": "📲", "laptop": "💻", "keyboard": "⌨️", "desktop computer": "🖥️", "printer": "🖨️", "computer mouse": "🖱️", "trackball": "🖲️", "joystick": "🕹️", "clamp": "🗜️", "computer disk": "💽", "floppy disk": "💾", "optical disk": "💿", "dvd": "📀", "videocassette": "📼", "camera": "📷", "camera with flash": "📸", "video camera": "📹", "movie camera": "🎥", "film projector": "📽️", "film frames": "🎞️", "telephone receiver": "📞", "telephone": "☎️", "pager": "📟", "fax machine": "📠", "television": "📺", "radio": "📻", "studio microphone": "🎙️", "level slider": "🎚️", "control knobs": "🎛️", "compass": "🧭", "stopwatch": "⏱️", "timer clock": "⏲️", "alarm clock": "⏰", "mantelpiece clock": "🕰️", "hourglass done": "⌛", "hourglass not done": "⏳", "satellite antenna": "📡", "battery": "🔋", "electric plug": "🔌", "light bulb": "💡", "flashlight": "🔦", "candle": "🕯️", "diya lamp": "🪔", "fire extinguisher": "🧯", "oil drum": "🛢️", "money with wings": "💸", "dollar banknote": "💵", "yen banknote": "💴", "euro banknote": "💶", "pound banknote": "💷", "money bag": "💰", "credit card": "💳", "gem stone": "💎", "balance scale": "⚖️", "toolbox": "🧰", "wrench": "🔧", "hammer": "🔨", "hammer and pick": "⚒️", "hammer and wrench": "🛠️", "pick": "⛏️", "nut and bolt": "🔩", "gear": "⚙️", "chains": "⛓️", "magnet": "🧲", "pistol": "🔫", "bomb": "💣", "dynamite": "🧨", "axe": "🪓", "kitchen knife": "🔪", "dagger": "🗡️", "crossed swords": "⚔️", "shield": "🛡️", "cigarette": "🚬", "coffin": "⚰️", "headstone": "🪦", "funeral urn": "⚱️", "amphora": "🏺", "crystal ball": "🔮", "prayer beads": "📿", "nazar amulet": "🧿", "barber pole": "💈", "alembic": "⚗️", "telescope": "🔭", "microscope": "🔬", "hole": "🕳️", "adhesive bandage": "🩹", "stethoscope": "🩺", "pill": "💊", "syringe": "💉", "dna": "🧬", "microbe": "🦠", "petri dish": "🧫", "test tube": "🧪", "thermometer": "🌡️", "broom": "🧹", "basket": "🧺", "roll of paper": "🧻", "toilet": "🚽", "potable water": "🚰", "shower": "🚿", "bathtub": "🛁", "person taking bath": "🛀", "soap": "🧼", "toothbrush": "🪥", "razor": "🪒", "sponge": "🧽", "bottle with popping cork": "🧴", "bellhop bell": "🛎️", "key": "🔑", "old key": "🗝️", "door": "🚪", "chair": "🪑", "couch and lamp": "🛋️", "bed": "🛏️", "sleeping accommodation": "🛌", "teddy bear": "🧸", "framed picture": "🖼️", "mirror": "🪞", "window": "🪟", "shopping bags": "🛍️", "shopping cart": "🛒", "wrapped gift": "🎁", "balloon": "🎈", "party popper": "🎉", "confetti ball": "🎊", "ribbon": "🎀", "birthday cake": "🎂", "jack o lantern": "🎃", "christmas tree": "🎄", "fireworks": "🎆", "sparkler": "🎇", "sparkles": "✨", "tanabata tree": "🎋", "pine decoration": "🎍", "japanese dolls": "🎎", "carp streamer": "🎏", "wind chime": "🎐", "moon viewing ceremony": "🎑", "red envelope": "🧧", "reminder ribbon": "🎗️", "admission tickets": "🎟️", "ticket": "🎫", "military medal": "🎖️", "trophy": "🏆", "sports medal": "🏅", "1st place medal": "🥇", "2nd place medal": "🥈", "3rd place medal": "🥉", "soccer ball": "⚽", "basketball": "🏀", "american football": "🏈", "baseball": "⚾", "softball": "🥎", "tennis": "🎾", "volleyball": "🏐", "rugby football": "🏉", "8 ball": "🎱", "yo yo": "🪀", "ping pong": "🏓", "badminton": "🏸", "ice hockey": "🏒", "field hockey": "🏑", "lacrosse": "🥍", "cricket game": "🏏", "boomerang": "🪃", "goal net": "🥅", "flag in hole": "⛳", "kite": "🪁", "bow and arrow": "🏹", "fishing pole": "🎣", "diving mask": "🤿", "boxing glove": "🥊", "martial arts uniform": "🥋", "running shirt": "🎽", "skateboard": "🛹", "sled": "🛷", "ice skate": "⛸️", "curling stone": "🥌", "skis": "🎿", "skier": "⛷️", "snowboarder": "🏂", "parachute": "🪂", "person lifting weights": "🏋️", "person golfing": "🏌️", "horse racing": "🏇", "person in lotus position": "🧘", "person surfing": "🏄", "person swimming": "🏊", "person playing water polo": "🤽", "person rowing boat": "🚣", "person climbing": "🧗", "person mountain biking": "🚵", "person biking": "🚴", "rosette": "🏵️", "circus tent": "🎪", "person juggling": "🤹", "performing arts": "🎭", "ballet shoes": "🩰", "artist palette": "🎨", "clapper board": "🎬", "microphone": "🎤", "headphone": "🎧", "musical score": "🎼", "musical note": "🎵", "musical notes": "🎶", "long drum": "🪘", "drum": "🥁", "musical keyboard": "🎹", "guitar": "🎸", "banjo": "🪕", "trumpet": "🎺", "saxophone": "🎷", "accordion": "🪗", "violin": "🎻", "game die": "🎲", "spade suit": "♠️", "heart suit": "♥️", "diamond suit": "♦️", "club suit": "♣️", "chess pawn": "♟️", "joker": "🃏", "mahjong red dragon": "🀄", "flower playing cards": "🎴", "direct hit": "🎯", "bowling": "🎳", "video game": "🎮", "slot machine": "🎰", "puzzle piece": "🧩", "nesting dolls": "🪅", "pinata": "🪆"
}

class EmojiKeyboard(QtWidgets.QMainWindow):
    def __init__(self, reset_settings=False):
        super().__init__()
        self.setWindowTitle("MyEmojiBoard")
        self.setWindowFlags(QtCore.Qt.WindowType.Window | QtCore.Qt.WindowType.WindowStaysOnTopHint)
        self.default_emoji = "❤️"  # Default emoji for icon only
        
        # Settings file path
        self.settings_file = os.path.expanduser("~/.config/myEmojiboard/settings.json")
        
        # Load or reset settings
        if reset_settings:
            self.reset_settings()
        else:
            self.load_settings()
        
        # Set up keyboard shortcuts
        self.setup_shortcuts()
        
        # Set default icon
        self.set_emoji_icon(self.default_emoji)
        
        # Central widget
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout
        layout = QtWidgets.QVBoxLayout()
        layout.setSpacing(5)  # Reduce spacing between widgets
        layout.setContentsMargins(5, 5, 5, 5)  # Reduce margins
        central_widget.setLayout(layout)
        
        # Search
        self.search = QtWidgets.QLineEdit()
        self.search.setPlaceholderText("Search emojis...")
        layout.addWidget(self.search)
        
        # Scroll area
        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        
        # Emoji container
        self.emoji_widget = QtWidgets.QWidget()
        self.emoji_layout = QtWidgets.QGridLayout()
        self.emoji_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop | QtCore.Qt.AlignmentFlag.AlignRight)
        
        # Make layout more compact
        self.emoji_layout.setSpacing(2)  # Reduce spacing between buttons
        self.emoji_layout.setContentsMargins(2, 2, 2, 2)  # Reduce margins
        
        self.emoji_widget.setLayout(self.emoji_layout)
        
        # Set fixed size policy to prevent scaling
        self.emoji_widget.setSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        
        # Create buttons
        self.buttons = []
        cols = 10
        for i, (description, emoji) in enumerate(EMOJI_DICT.items()):
            row = i // cols
            col = i % cols
            
            btn = QtWidgets.QPushButton(emoji)
            btn.setFixedSize(30, 30)  # Smaller buttons
            btn.setFont(QtGui.QFont("", 14))  # Smaller font
            btn.clicked.connect(lambda checked, e=emoji: self.copy_emoji(e))
            btn.setToolTip(f"{description} - {emoji}")
            
            # Remove button borders for compact display
            btn.setStyleSheet("QPushButton { border: none; background: transparent; padding: 0px; margin: 0px; }")
            
            # Store description for filtering
            btn.description = description
            
            self.emoji_layout.addWidget(btn, row, col, QtCore.Qt.AlignmentFlag.AlignTop | QtCore.Qt.AlignmentFlag.AlignRight)
            self.buttons.append(btn)
        
        scroll.setWidget(self.emoji_widget)
        layout.addWidget(scroll)
        
        # Connect search
        self.search.textChanged.connect(self.filter_emojis)
        
        # Connect close event to save settings
        self.closeEvent = self.save_settings_on_close
    
    def setup_shortcuts(self):
        """Set up keyboard shortcuts"""
        # Ctrl+C to close
        close_shortcut = QtGui.QShortcut(QtGui.QKeySequence("Ctrl+C"), self)
        close_shortcut.activated.connect(self.close)
    
    def load_settings(self):
        """Load window settings from file"""
        try:
            os.makedirs(os.path.dirname(self.settings_file), exist_ok=True)
            if os.path.exists(self.settings_file):
                with open(self.settings_file, 'r') as f:
                    settings = json.load(f)
                    self.resize(settings.get('width', 400), settings.get('height', 300))
                    self.move(settings.get('x', 100), settings.get('y', 100))
            else:
                # Default settings
                self.resize(400, 300)
                self.move(100, 100)
        except Exception as e:
            print(f"Error loading settings: {e}")
            self.resize(400, 300)
            self.move(100, 100)
    
    def reset_settings(self):
        """Reset settings to default values"""
        try:
            if os.path.exists(self.settings_file):
                os.remove(self.settings_file)
        except Exception as e:
            print(f"Error resetting settings: {e}")
        self.resize(400, 300)
        self.move(100, 100)
    
    def save_settings(self):
        """Save current window settings to file"""
        try:
            os.makedirs(os.path.dirname(self.settings_file), exist_ok=True)
            settings = {
                'width': self.width(),
                'height': self.height(),
                'x': self.x(),
                'y': self.y()
            }
            with open(self.settings_file, 'w') as f:
                json.dump(settings, f)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def save_settings_on_close(self, event):
        """Save settings when window is closed"""
        self.save_settings()
        event.accept()
    
    def copy_emoji(self, emoji):
        clipboard = QtWidgets.QApplication.clipboard()
        clipboard.setText(emoji)
        print(f"Copied: {emoji}")
        
        # Update window icon with the copied emoji
        self.set_emoji_icon(emoji)
    
    
    def set_emoji_icon(self, emoji):
        """Set window icon to emoji"""
        try:
            # Create a pixmap from emoji text
            pixmap = QtGui.QPixmap(32, 32)
            pixmap.fill(QtCore.Qt.GlobalColor.transparent)
            
            painter = QtGui.QPainter(pixmap)
            painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
            
            # Set font for emoji
            font = QtGui.QFont("", 24)
            painter.setFont(font)
            
            # Draw emoji centered
            painter.drawText(pixmap.rect(), QtCore.Qt.AlignmentFlag.AlignCenter, emoji)
            painter.end()
            
            # Set as window icon
            self.setWindowIcon(QtGui.QIcon(pixmap))
        except Exception as e:
            print(f"Error setting emoji icon: {e}")
    
    def filter_emojis(self, text):
        text = text.lower()
        
        # Get visible buttons (matching search)
        visible_buttons = []
        for btn in self.buttons:
            if not text or text in btn.description.lower():
                visible_buttons.append(btn)
            else:
                btn.hide()
        
        # Clear the layout
        for btn in self.buttons:
            self.emoji_layout.removeWidget(btn)
        
        # Re-add visible buttons in grid order
        cols = 10
        for i, btn in enumerate(visible_buttons):
            row = i // cols
            col = i % cols
            self.emoji_layout.addWidget(btn, row, col, QtCore.Qt.AlignmentFlag.AlignTop | QtCore.Qt.AlignmentFlag.AlignRight)
            btn.show()

def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Simple Emoji Keyboard")
    parser.add_argument("-r", "--reset", action="store_true", 
                       help="Reset window settings to default values")
    args = parser.parse_args()
    
    app = QtWidgets.QApplication(sys.argv)
    window = EmojiKeyboard(reset_settings=args.reset)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
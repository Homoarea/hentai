from enum import Enum,unique
from ehentai.__version__ import __version__
@unique
class CATS(Enum):
    Doujinshi=1021
    Manga=1019
    Artist_CG=1015
    Game_CG=1007
    Western=511
    Non_H=767
    Image_Set=991
    Cosplay=959
    Asian_Porn=895
    Misc=1022

CATS_BG_COLOR={
    "Doujinshi":"\x1b[48;5;9m",
    "Manga":"\x1b[48;5;214m",
    "Artist CG":"\x1b[48;5;184m",
    "Game CG":"\x1b[48;5;28m",
    "Western":"\x1b[48;5;112m",
    "Non-H":"\x1b[48;5;44m",
    "Image Set":"\x1b[48;5;26m",
    "Cosplay":"\x1b[48;5;128m",
    "Asian Porn":"\x1b[48;5;212m",
    "Misc":"\x1b[48;5;250m",
}
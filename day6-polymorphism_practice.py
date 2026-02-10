# Polymorphism - many + forms

# 1. method overriding -- 2 classes with same method
# 2. method overloading -- 1 class with same methods

# syntax
# class class_name1:
#     def __init__():        # optional
#         # initialization

#     def method1():
#         # implementation

# class class_name2():
#     def __init__():         # optional
#         # initialization

#     def method1():
#         # implementation

# obj1=class_name2()
# pbj1.method1()              # child class method gets executed


# METHOD OVERRIDING
class media_player:
    def play(self):
        print("playing media")

class audio_player(media_player):
    def play(self):
        print("playing audio")

class video_player(media_player):
    def play(self):
        print("playing video")

AP=audio_player()
AP.play()
VP=video_player()
VP.play()

# METHOD OVERLOADING

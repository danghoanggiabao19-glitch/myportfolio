import sys

from time import sleep

def printLyrics():
    lines = [
        ("I wanna da-", 0.06),  #1
        ("I wanna dance in the lights", 0.05),  #2
        ("I wanna ro-", 0.07),  #3
        ("I wanna rock your body", 0.08),  #4
        ("I wanna go", 0.08),  #5
        ("I wanna go for a ride", 0.068),  #6
        ("Hop in the music and", 0.07),  #7
        ("Rock your body", 0.08),  #8
        ("Rock that body", 0.069),  #9
        ("Come on, come on", 0.035),  #10
        ("Rock that body", 0.05),  #11
        ("(Rock your body)", 0.03),  #12
        ("Rock that boy", 0.049),  #13
        ("Come on, come on", 0.035),  #14
        ("Rock that body", 0.08),  #15
    ]

    for text, delay in lines:
        for char in text:
            print(char, end="")
            sys.stdout.flush()
            sleep(delay)
        print()  # xuống dòng giữa các câu
        sleep(0.3)  # nghỉ một chút giữa các dòng

# Gọi hàm để chạy thử
printLyrics()

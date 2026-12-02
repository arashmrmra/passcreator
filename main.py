import random
import string
import pyperclip

keyboard = list(string.ascii_letters + string.digits + string.punctuation)

random.shuffle(keyboard)
pyperclip.copy("".join(keyboard[:25]))
print("Password Generated and Copied!")

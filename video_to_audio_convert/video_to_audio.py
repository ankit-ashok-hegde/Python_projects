# video to audio converter in python
import moviepy.editor
import tkFileDialog as filedialog
from tkFileDialog import *

vedio = askopenfilename()
vdeo1 = vedio
vdeo1 = vdeo1.split("/").pop().split(".")[0]
print(vdeo1)
print("File "+str(vdeo1)+" is selected")
vedio = moviepy.editor.VideoFileClip(vedio)

audio = vedio.audio
name = str(vdeo1)+".mp3"
print("The converted song is named \""+str(name)+"\" by default")

k = str(raw_input("Would you like to rename it ? [Y/N]: "))
if k == "Y" or k == "y" :
	print("Please recommend the name :")
	name = raw_input()+".mp3"
	

audio.write_audiofile(name)

print("completed")

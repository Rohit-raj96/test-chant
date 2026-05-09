from gtts import gTTS 
from pydub import AudioSegment 

chant = "Om Namah Shivaya" 
person_name = "Rohit Garg" 

# Create chant audio 
tts = gTTS(text=chant, lang='en') 
tts.save("chant.mp3") 
chant_audio = AudioSegment.from_mp3("chant.mp3") 

# Repeat 108 times 
final_audio = chant_audio * 108 

# Personalized ending prayer 
ending_text = f""" 
May Lord Shiva bless {person_name} with peace, happiness, health, prosperity and spiritual awakening. 
Om Shanti Shanti Shanti. 
""" 

tts2 = gTTS(text=ending_text, lang='en') 
tts2.save("ending.mp3") 
ending_audio = AudioSegment.from_mp3("ending.mp3") 

# Combine 
combined = final_audio + ending_audio 

# Export 
combined.export("shiv_chant_108.mp3", format="mp3") 

print("MP3 created successfully!")

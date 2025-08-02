import pandas as pd
import numpy as np
import re 
import emoji
from collections import Counter
import matplotlib.pyplot as plt
from PIL import Image
from wordcloud import WordCloud, STOPWORDS, ImageColorGenerator

# Extract the Date time
def date_time(s):
    pattern='^([0-9]+)(\/)([0-9]+)(\/)([0-9]+), ([0-9]+):([0-9]+) -'
    result=re.match(pattern, s)
    if result:
        return True
    return False 

# Extract contacts
def find_contact(s):
    s=s.split(":")
    if len(s)==2:
        return True
    else:
        return False
    
# Extract Message
def getMessage(line):
    splitline=line.split(' - ')
    datetime= splitline[0];
    date, time= datetime.split(', ')
    message=" ".join(splitline[1:])
    
    if find_contact(message):
        splitmessage=message.split(": ")
        author=splitmessage[0]
        message=splitmessage[1]
    else:
        author=None
    return  date, time, author, message    


data = []
#conversation = 'WhatsApp Chat with BCA2020_AMITY_official.txt'
conversation1 ='WhatsApp Chat with Amitians.txt'
with open(conversation1, encoding="utf-8") as fp:
    fp.readline()
    messageBuffer=[]
    date, time, author = None, None, None
    while True:
        line = fp.readline()
        if not line:
            break
        line=line.strip()
        if date_time(line):
            if len(messageBuffer)>0:
                data.append([date,time,author,' '.join(messageBuffer)])
            messageBuffer.clear()
            date,time,author,message=getMessage(line)
            messageBuffer.append(message)
        else:
            messageBuffer.append(line)

df = pd.DataFrame(data,columns=["Date","Time","Contact","Message"])
df['Date'] = pd.to_datetime(df['Date'])
data=df.dropna()
import nltk
nltk.download('vader_lexicon')

from nltk.sentiment.vader import SentimentIntensityAnalyzer
sentiments = SentimentIntensityAnalyzer()
data["positive"]=[sentiments.polarity_scores(i)["pos"] for i in data["Message"]]
data["negative"]=[sentiments.polarity_scores(i)["neg"] for i in data["Message"]]
data["neutral"]=[sentiments.polarity_scores(i)["neu"] for i in data["Message"]]

print(data.head(50))

x=sum(data["positive"])
y=sum(data["negative"])
z=sum(data["neutral"])

def score(a,b,c):
  if(a>b) and (a>c):
    print("Positive")
  if(b>c) and (b>c):
    print("Negative")
  if(c>a) and (c>b):
    print("Neutral")
score(x,y,z)

print(df.Contact.unique())

def split_count(text):
    emoji_list = []
    data = regex.findall(r'\X',text)
    for word in data:
        if any(char in emoji.UNICODE_EMOJI for char in word):
            emoji_list.append(word)

    return emoji_list

import regex
df["emoji"] = df["Message"].apply(split_count)
emojis = sum(df['emoji'].str.len())
print(df.head(50))


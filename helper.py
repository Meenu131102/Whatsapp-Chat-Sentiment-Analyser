from  urlextract import URLExtract
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
import numpy as np

extract = URLExtract()

#Statistics
def fetch_stats(selected_user,df):
    #for selected user
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    #fetch number of messages
    num_messages = df.shape[0]
    #fetching number of words
    words = []
    for message in df['message']:
        words.extend(message.split())
    num_media = df[df['message'] == "<Media omitted>\n"].shape[0]

    links = []
    for message in df['message']:
        links.extend(extract.find_urls(message))
    
    return num_messages,len(words),num_media,len(links)

#most busy users
def most_busy_users(df):
    df = df[df['user'] != 'group_notification']
    x=df['user'].value_counts().head()
    df = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns = {'index':'name','user':'percent'})
    df.index = np.arange(1,len(df)+1)


    return x,df

#Creating Word cloud
def create_wordcld(selected_user,df):
    f = open('stop_hinglish.txt','r')
    stop_words = f.read()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    
    temp = df[df['user'] != 'group_notification'] #all users except group_notifications
    temp = temp[temp['message'] != '<Media omitted>\n']
    def remove_stop_word(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
                return " ".join(y)
    wc  = WordCloud(width = 500, height=500, min_font_size =10, background_color='white')
    temp['message'] = temp['message'].apply(remove_stop_word)
    df_wc = wc.generate(temp['message'].str.cat(sep = " "))

    return df_wc

#Sentiment Analysis
def sentiment_analysis(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    x = df['positive'].sum()
    print(x)
    y = df['negative'].sum()
    print(y) 
    z = df['neutral'].sum()
    print(z)
    labels = ['Positive', 'Negative', 'Neutral']
    values = [x,y,z]
    sentiment_df = pd.DataFrame(list(zip(labels, values)),columns = ['Sentiment','TotalPolarity'])
    sentiment_df.index = np.arange(1,len(sentiment_df)+1)
    #sentiment_df = sentiment_df.shift()[1:]
    
    return sentiment_df

#most common words
def most_common_words(selected_user,df):
    f = open('stop_hinglish.txt','r')
    stop_words = f.read()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    
    temp = df[df['user'] != 'group_notification'] #all users except group_notifications
    temp = temp[temp['message'] != '<Media omitted>\n'] #all messages except <Media omitted>\n
    words = []
    for message in temp['message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)
    from collections import Counter#Counter is used for checking the frequency
    most_common_df = pd.DataFrame(Counter(words).most_common(15),columns = ['Frequent Messages','Count'])
    most_common_df.index = np.arange(1,len(most_common_df)+1)
    return most_common_df

#emoji Analysis
def emoji_dis(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    words=[]
    for messages in df['message']:
        words.extend(messages.split())
    mystr=""
    for x in words:
        mystr=mystr + " "+ x
        
    myemoji=emoji.emoji_list(mystr)

    pre_final_emoji_list=[]
    for i in range(len(myemoji)):
        pre_final_emoji_list.extend(myemoji[i]['emoji'])
    emojis_to_be_removed=['','🏻']
    final_emoji_list=[]
    for items in pre_final_emoji_list:
        if items not in emojis_to_be_removed:
            final_emoji_list.append(items)
    emoji_df = pd.DataFrame(Counter(final_emoji_list).most_common(len(Counter(final_emoji_list))),columns = ['Emojis','Count'])
    emoji_df_pie = pd.DataFrame(Counter(final_emoji_list).most_common(10),columns = ['Emojis','Count'])
    emoji_df.index = np.arange(1,len(emoji_df)+1)
    return emoji_df,emoji_df_pie
          
def timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    timeline_plot = df.groupby(['year','month_num','month']).count()['message'].reset_index()
    timeline = df.groupby(['year','month']).count()['message'].reset_index()
    time = []
    for i in range(timeline_plot.shape[0]):
        time.append(timeline_plot['month'][i] + "-"+str(timeline_plot['year'][i]))
    timeline['time'] = time
    timeline_plot['time'] = time
    timeline.index = np.arange(1,len(timeline)+1)
    return timeline_plot,timeline

def activity_heatmap(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    return user_heatmap













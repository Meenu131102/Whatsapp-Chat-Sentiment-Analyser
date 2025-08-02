import re
import pandas as pd
from datetime import datetime 
def preprocess(data):
    pattern = r'\[\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}:\d{2}\s(?:AM|PM)\]\s'
    messages = re.split(pattern,data)[1:]
    dates = re.findall(pattern, data)
    dates = [re.sub(r'[\[\]]', '', date).strip() for date in dates]

    df = pd.DataFrame({'user_message':messages, 'message_date':dates})
    # loop through the DataFrame and convert the date format
    df['message_date'] = pd.to_datetime(df['message_date'], format='%d/%m/%y, %I:%M:%S %p', errors='coerce')
    # print the updated DataFrame
    print(df['message_date'])
    
    df.rename(columns={'message_date': 'date-time'}, inplace=True)
    df.head()
    
    users = []
    messages = []
    for message in df['user_message']:
        entry = re.split('([\w\W]+?):\s',message)
        if entry[1:]:
            users.append(entry[1])
            messages.append(entry[2])
        else:
            users.append('group_notification')
            messages.append(entry[0])
        
    df['user'] = users
    df['message'] = messages
    df.drop(columns = ['user_message'],inplace=True)

    df['only_date'] = df['date-time'].dt.date
    df['year'] = df['date-time'].dt.year
    df['month'] = df['date-time'].dt.month_name()
    df['month_num'] = df['date-time'].dt.month
    df['day'] = df['date-time'].dt.day
    df['day_name'] = df['date-time'].dt.day_name()
    df['hour'] = df['date-time'].dt.hour
    df['minute'] = df['date-time'].dt.minute
    df['second'] = df['date-time'].dt.second

    df['hour'] = df['hour'].fillna(0).astype(int)

# Generate period column safely
    df['period'] = df['hour'].apply(lambda x: f"{x}-00" if x == 23 else ("00-1" if x == 0 else f"{x}-{x+1}"))



    import nltk
    nltk.download('vader_lexicon')
    from nltk.sentiment.vader import SentimentIntensityAnalyzer
    sentiments = SentimentIntensityAnalyzer()
    df['positive'] = df['message'].apply(lambda x: sentiments.polarity_scores(x)["pos"])
    df['negative'] = df['message'].apply(lambda x: sentiments.polarity_scores(x)["neg"])
    df['neutral'] = df['message'].apply(lambda x: sentiments.polarity_scores(x)["neu"])

   
    return df
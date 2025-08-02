import streamlit as st
import preprocessor, helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title("Whatsapp Chat Analyzer")

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)

    user_list = df['user'].unique().tolist()
    if 'group_notification' in user_list:
        user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Users Involved in Chat", user_list)
    
    if st.sidebar.button("Show Analysis"):
        num_messages, words, num_media, links = helper.fetch_stats(selected_user, df)
        st.title("Whatsapp Chat Analysis")
        st.markdown(f"<p style='font-size:35px; color:white'>{selected_user}</p>", unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.header("Total Messages")
            st.title(f"{num_messages:,}")
        with col2:
            st.header("Total Words")
            st.title(f"{words:,}")
        with col3:
            st.header("Total Media")
            st.title(f"{num_media:,}")
        with col4:
            st.header("Links Shared")
            st.title(f"{links:,}")

        st.title('Sentiment Analysis')
        sentiment_df = helper.sentiment_analysis(selected_user, df)
        col1, col2 = st.columns(2)
        with col1:
            fig, ax = plt.subplots()
            ax.pie(sentiment_df['TotalPolarity'], labels=sentiment_df['Sentiment'], autopct="%0.2f")
            st.pyplot(fig)
        with col2:
            st.dataframe(sentiment_df)

        st.title('Monthly Timeline')
        timeline_plot, timeline = helper.timeline(selected_user, df)
        fig, ax = plt.subplots()
        ax.plot(timeline_plot['time'], timeline_plot['message'], color='green')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
        st.dataframe(timeline)

        st.title("Weekly Activity Map")
        user_heatmap = helper.activity_heatmap(selected_user, df)
        fig, ax = plt.subplots()
        sns.heatmap(user_heatmap, cmap="Greens", ax=ax)
        st.pyplot(fig)

        if selected_user == 'Overall':
            st.title('Most Busy Users')
            x, new_df = helper.most_busy_users(df)
            col1, col2 = st.columns(2)
            with col1:
                fig, ax = plt.subplots()
                ax.bar(x.index, x.values, color='green')
                plt.xticks(rotation='vertical')
                st.pyplot(fig)
            with col2:
                st.dataframe(new_df)

        st.title('Top 15 Frequent Words')
        most_common_df = helper.most_common_words(selected_user, df)
        fig, ax = plt.subplots()
        ax.barh(most_common_df['Frequent Messages'], most_common_df['Count'], color='#128C7E')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)

        st.title('Word Cluster')
        df_wc = helper.create_wordcld(selected_user, df)
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        ax.axis("off")
        st.pyplot(fig)

        st.title('Top 10 Frequent Emojis')
        emoji_df, emoji_df_pie = helper.emoji_dis(selected_user, df)
        col1, col2 = st.columns(2)
        with col1:
            fig, ax = plt.subplots()
            ax.pie(emoji_df_pie['Count'], labels=emoji_df_pie['Emojis'], autopct="%0.2f")
            st.pyplot(fig)
        with col2:
            st.dataframe(emoji_df)
    else:
        st.markdown('<p style="text-align:center;font-size:80px; color:#128C7E">Analysis will be shown here</p>', unsafe_allow_html=True)
        st.markdown('<p style="text-align:center;font-size:50px; color:#128C7E">Click on "Show Analysis"</p>', unsafe_allow_html=True)

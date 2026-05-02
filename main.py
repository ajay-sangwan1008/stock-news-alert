import requests
from twilio.rest import Client
import os
from dotenv import load_dotenv

STOCK_NAME = "AMZN"
COMPANY_NAME = "Amazon.com Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"


load_dotenv()

STOCK_API_KEY = os.getenv("STOCK_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH_KEY = os.getenv("TWILIO_AUTH_KEY")

stock_params={
    "function": "TIME_SERIES_DAILY",
        "symbol": STOCK_NAME,
        "apikey": STOCK_API_KEY
    }
response=requests.get(STOCK_ENDPOINT, params=stock_params )
data=response.json()["Time Series (Daily)"]
data_list=[value for (key, value) in data.items()]
yesterday_data=data_list[0]
print(yesterday_closing_price)
yesterday_closing_price=yesterday_data["4. close"]

day_before_yesterday_data=data_list[1]
day_before_yesterday_closing_price=day_before_yesterday_data["4. close"]
print(day_before_yesterday_closing_price)

difference = float(yesterday_closing_price) - float(day_before_yesterday_closing_price)
print(difference)

updown = None
if difference > 0:
    updown = "🔺"
else:    
    updown = "🔻"
diff_percent = round((difference / float(yesterday_closing_price)) * 100)
print(diff_percent)
if abs(diff_percent) >= 1:
    news_params = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
        }
    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    articles = news_response.json()["articles"]
    print(articles)
    three_Articles = articles[:3]
    print(three_Articles)

    formatted_articles = [f"{STOCK_NAME} {updown} {abs(diff_percent)}% \nHeadline: {article['title']}. \nBrief: {article['description']}" for article in three_Articles]



    client = Client(TWILIO_SID, TWILIO_AUTH_KEY)
    for article in formatted_articles:
        message = client.messages.create(
            body=article,
            from_=os.getenv("TWILIO_NUMBER"),
            to=os.getenv("MY_NUMBER")
           )

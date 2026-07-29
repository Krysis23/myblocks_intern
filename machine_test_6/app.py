import requests
from bs4 import BeautifulSoup
import google.generativeai as genai


genai.configure(api_key="api_key")

model = genai.GenerativeModel("gemini-2.5-flash")

url = "https://news.ycombinator.com"

page = requests.get(url)

soup = BeautifulSoup(page.text, "html.parser")

titles = soup.find_all("span", class_="titleline")

text = ""

for title in titles[:10]:
    text += title.text + "\n"

prompt = f"""
Summarize the following news headlines:

{text}
"""

response = model.generate_content(prompt)

print("\n===== NEWS HEADLINES =====\n")
print(text)

print("\n===== AI SUMMARY =====\n")
print(response.text)
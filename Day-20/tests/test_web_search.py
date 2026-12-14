from dotenv import load_dotenv

from tools.web_search import web_search

load_dotenv()
print(web_search("latest news on AI agents"))
print(web_search(""))

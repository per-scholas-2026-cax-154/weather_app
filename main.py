# TODO: Fix the imports below!
# We want to use get_weather() and format_temp()
import utils.fetcher
from utils.formatter import format_temp
# from utils import fetcher

print("--- WEATHER DASHBOARD ---")
raw_temp = utils.fetcher.get_weather()
print(f"Current Temperature: {format_temp(raw_temp)}")

import requests 
import random
from bs4 import BeautifulSoup
print('-- Generating your random Steam game... --\n')
def game_finder(url_page=1, game_list=None):
    if game_list is None:
        game_list = []
    url = f'https://steamcharts.com/top/p.{url_page}'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    steam_games = soup.find_all('tr')

    for games in steam_games:
        game_name = games.find('a', href=True)
        if game_name:
            game_list.append(game_name.text)

    url_page += 1
    if url_page <= 50:
        return game_finder(url_page=url_page, game_list=game_list)
    else:
        return game_list

game_list = game_finder(url_page=1)
random_game = random.choice(game_list)
print(f'Your random Steam game is: {random_game}')